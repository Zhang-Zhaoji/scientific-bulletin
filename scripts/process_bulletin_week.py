"""Resume source enrichment, ROR normalization and complete LLM curation for a week."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.evaluation_cache import evaluation_revision, evaluation_signature, load_evaluations
from src.paper_identity import paper_key
from src.weekly_collection import filter_date_range, merge_groups
from src.weekly_io import file_digest, read_json, read_jsonl, write_json, write_jsonl


def finalize_evaluations(papers, evaluated):
    """Require a complete set before restoring corpus order and non-model metadata."""
    if evaluated.keys() != papers.keys():
        raise ValueError(f'Incomplete evaluation: {len(evaluated)}/{len(papers)}')
    final = []
    for key, paper in papers.items():
        row = evaluated[key]
        row['paper'].update(raw_data=paper, title=paper['title'], authors=paper.get('authors', []),
                            abstract=paper.get('abstract', ''), date=paper['date'])
        if len((paper.get('abstract') or '').strip()) < 50:
            row['input_quality_warning'] = 'Source abstract unavailable; assessment based on limited metadata.'
        final.append(row)
    return final


class WeeklyRun:
    def __init__(self, args):
        self.args = args
        self.stamp = args.date.strftime('%Y%m%d')
        self.run = ROOT / 'tmps' / f'pipeline_{self.stamp}'
        self.run.mkdir(parents=True, exist_ok=True)
        self.status = self.run / 'processing_status.json'
        self.result = ROOT / 'LLM_Results' / f'LLM_results_{self.stamp}.json'
        self.state = read_json(self.status) if self.status.exists() else {'completed_stages': []}
        self.state.update(pid=os.getpid(), status='running', date_range=[str(args.start_date), str(args.date)])
        self.inputs = self.state.setdefault('stage_inputs', {})

    def update(self, stage, **fields):
        self.state.update(stage=stage, updated_at=datetime.now().isoformat(), **fields)
        write_json(self.status, self.state)
        print(f'{stage}: {fields}', flush=True)

    def complete(self, stage, digest=None):
        if stage not in self.state['completed_stages']:
            self.state['completed_stages'].append(stage)
        if digest is not None:
            self.inputs[stage] = digest

    def command(self, stage, arguments):
        log_path = ROOT / 'logs' / f'{stage}_{self.stamp}.log'
        log_path.parent.mkdir(exist_ok=True)
        self.update(stage, log=str(log_path))
        with log_path.open('a', encoding='utf-8') as stream:
            subprocess.run([sys.executable, '-u', '-B', *arguments], cwd=ROOT,
                           stdout=stream, stderr=subprocess.STDOUT, check=True)

    def validate(self, rows, name):
        if not rows:
            raise ValueError(f'{name} is empty')
        if len(filter_date_range(rows, self.args.start_date, self.args.date)) != len(rows):
            raise ValueError(f'{name} has out-of-range or unknown publication dates')
        keys = [paper_key(p) for p in rows]
        if len(set(keys)) != len(keys):
            raise ValueError(f'{name} contains duplicate publication identities')
        return keys

    def prepare_raw(self, raw):
        supplement = self.args.supplement
        papers = read_jsonl(raw)
        digest = file_digest(raw)
        if supplement:
            extra_digest = file_digest(supplement)
            if self.inputs.get('supplement') != [extra_digest, digest]:
                extra = read_jsonl(supplement)
                if len(filter_date_range(extra, self.args.start_date, self.args.date)) != len(extra):
                    raise ValueError('Supplement has unknown or out-of-range publication dates')
                shutil.copy2(raw, self.run / f'raw_before_supplement_{digest}.jsonl')
                papers = merge_groups([papers, extra])
                write_jsonl(raw, papers)
                digest = file_digest(raw)
                self.complete('supplement', [extra_digest, digest])

        keys = self.validate(papers, 'raw')
        counts = dict(Counter(p.get('source') for p in papers))
        summary_path = raw.with_name(f'summary_{self.args.date}.json')
        if summary_path.exists():
            summary = read_json(summary_path)
            summary.update(merged_count=len(papers), date_range=self.state['date_range'],
                           source_counts_after_merge=counts)
            if supplement:
                summary['supplement_file'] = str(supplement)
            write_json(summary_path, summary)
        self.update('raw_validated', paper_count=len(papers), source_counts=counts)
        return keys, digest

    def run_stage(self, stage, keys, digest, output, arguments):
        if self.inputs.get(stage) != digest or not output.exists():
            self.command(stage, [*arguments, '-o', str(output)])
        rows = read_jsonl(output)
        if self.validate(rows, stage) != keys:
            raise ValueError(f'{stage} changed paper identity or ordering')
        self.complete(stage, digest)
        return rows

    def prepare_corpus(self):
        raw = ROOT / 'getfiles' / f'all_papers_{self.args.date}.jsonl'
        enriched = raw.with_name(raw.stem + '_enriched.jsonl')
        refined = raw.with_name(raw.stem + '_enriched_ror_refined.jsonl')
        keys, digest = self.prepare_raw(raw)
        self.run_stage('source_enrichment', keys, digest, enriched, [
            'src/enrich_source_metadata.py', str(raw), '--cache-dir', str(self.run / 'source_cache'),
        ])
        rows = self.run_stage('ror_refine', keys, file_digest(enriched), refined, [
            'src/ror_refine_batch.py', '--input', str(enriched),
        ])
        return dict(zip(keys, rows))

    def retry_missing(self, papers, expected, revision, evaluated, first_attempt):
        for attempt in range(first_attempt, first_attempt + 3):
            pending = {key: signature for key, signature in expected.items() if key not in evaluated}
            if not pending:
                break
            subset = self.run / f'evaluation_pending_{attempt}.jsonl'
            output = self.run / f'evaluation_attempt_{attempt}.json'
            write_jsonl(subset, (papers[key] for key in pending))
            self.update('deepseek_eval', evaluated=len(evaluated), pending=len(pending), attempt=attempt)
            self.command(f'deepseek_eval_{attempt}', [
                'LLM_eval/main.py', '-i', str(subset), '-o', str(output),
                '--platform', 'DeepSeek', '--model', self.args.model, '-w', str(self.args.workers),
            ])
            if output.exists():
                rows, _ = load_evaluations([output], pending, self.args.model, revision, strict=True)
                evaluated.update(rows)

    def evaluate(self, papers):
        revision = evaluation_revision()
        model = self.args.model
        expected = {key: evaluation_signature(p, model, revision) for key, p in papers.items()}
        rechecks = self.run / 'historical_rechecks.json'
        excluded = {paper_key(r['paper']) for r in read_json(rechecks)} if rechecks.exists() else set()
        if excluded.intersection(expected):
            raise ValueError('Historical rechecks overlap the current corpus')

        attempts = sorted((int(p.stem.rsplit('_', 1)[-1]), p) for p in self.run.glob('evaluation_attempt_*.json'))
        paths = [path for _, path in attempts]
        if self.result.exists():
            paths.append(self.result)  # A valid final result takes precedence.
        evaluated, skipped = load_evaluations(paths, expected, model, revision, excluded)
        reused = len(evaluated)
        self.update('evaluation_cache', reused=reused, pending=len(papers) - reused,
                    skipped=skipped, evaluation_revision=revision)
        self.retry_missing(papers, expected, revision, evaluated, attempts[-1][0] + 1 if attempts else 1)
        final = finalize_evaluations(papers, evaluated)
        audit = dict(model_requested=model, evaluation_revision=revision, reused_evaluations=reused,
                     new_evaluations=len(final) - reused)
        if rechecks.exists():
            audit.update(historical_recheck_count=len(excluded), historical_rechecks=str(rechecks),
                         initial_evaluated_count=len(final) + len(excluded))
        return final, audit

    def save_results(self, papers, final, audit):
        audit.update(
            date_range=self.state['date_range'], source_counts=self.state['source_counts'],
            papers=len(papers), llm_result_count=len(final),
            missing_abstracts=sum(bool(r.get('input_quality_warning')) for r in final),
            papers_with_affiliation=sum(bool(p.get('affiliations')) for p in papers.values()),
            papers_with_ror=sum(any(a.get('ror_normalized_affiliation') for a in p.get('author_details', []))
                                for p in papers.values()),
            author_metrics_status='not requested; source metadata only',
            recommendation_distribution=dict(Counter(r['recommendation_tier'] for r in final)),
        )
        if self.result.exists():
            backup = self.run / f'previous_results_{file_digest(self.result)}.json'
            if not backup.exists():
                shutil.copy2(self.result, backup)
        write_json(self.result, final)
        write_json(ROOT / 'getfiles' / f'quality_{self.args.date}.json', audit)
        self.complete('deepseek_eval')
        self.update('complete', status='complete', **audit, result=str(self.result))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start-date', type=date.fromisoformat, required=True)
    parser.add_argument('--date', type=date.fromisoformat, required=True)
    parser.add_argument('--supplement', type=Path)
    parser.add_argument('--workers', type=int, default=20)
    parser.add_argument('--model', default='deepseek-flash')
    args = parser.parse_args()
    os.chdir(ROOT)
    os.environ['PYTHONUTF8'] = '1'
    week = WeeklyRun(args)
    try:
        papers = week.prepare_corpus()
        final, audit = week.evaluate(papers)
        week.save_results(papers, final, audit)
    except BaseException as error:
        week.update(week.state.get('stage', 'startup'), status='failed', error=str(error))
        raise


if __name__ == '__main__':
    main()
