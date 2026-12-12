"""Fetch the weekly PubMed journal list, or replay a network_live/pubmed_cache archive offline."""
import argparse
from collections import Counter
from datetime import date, datetime
import hashlib
import json
from pathlib import Path
import sys
import time

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.weekly_io import write_json, write_jsonl
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'scripts')]
from crawler_pubmed import DEFAULT_DELAY, NCBI_BASE_URL, parse_pubmed_article
from journal_identity import journal_matches
from supplement_bulletin_sources import INDEX_JOURNALS, OTHER_INDEX_JOURNALS, cached_get

JOURNALS = {**INDEX_JOURNALS, **OTHER_INDEX_JOURNALS}


def request_json(endpoint, params, cache, replay, page):
    """Use the same URL and digest as the existing journal source cache."""
    base = f'{NCBI_BASE_URL}/{endpoint}.fcgi'
    url = requests.Request('GET', base, params=params).prepare().url
    key = hashlib.sha256(url.encode()).hexdigest()[:20]
    page.update(url=url, cache_key=key)
    if not replay and not (cache / key).exists():
        time.sleep(DEFAULT_DELAY)
        try:
            cached_get(base, cache, params)
        except requests.HTTPError as exc:
            page['http_status'] = exc.response.status_code
            raise
    metadata = json.loads((cache / f'{key}.request.json').read_text('utf-8'))
    page.update(http_status=metadata['status'], retrieved_at=metadata.get('retrieved_at'))
    if metadata['url'] != url or metadata['status'] != 200:
        raise ValueError(f'Invalid cache evidence for {url}')
    body = json.loads((cache / key).read_text('utf-8'))
    if body.get('error'):
        raise ValueError(body['error'])
    return body


def search_ids(audit, cache, replay):
    ids, total = [], None
    while total is None or len(ids) < total:
        params = {'db': 'pubmed', 'term': audit['query'], 'retmode': 'json', 'retmax': 10000}
        if ids:
            params['retstart'] = len(ids)
        page = {'endpoint': 'esearch', 'offset': len(ids)}
        audit['pages'].append(page)
        result = request_json('esearch', params, cache, replay, page)['esearchresult']
        audit.setdefault('url', page['url'])
        if result.get('errorlist') or result.get('ERROR'):
            raise ValueError(result.get('errorlist') or result['ERROR'])
        declared, batch = int(result['count']), result['idlist']
        page.update(returned=len(batch), declared_total=declared, warnings=result.get('warninglist'))
        if int(result['retstart']) != len(ids) or (total is not None and total != declared):
            raise ValueError('PubMed count or page offset changed during retrieval')
        total = declared
        ids.extend(batch)
        audit.update(count=total, retrieved_ids=len(ids))
        if len(ids) > total or len(set(ids)) != len(ids) or (not batch and len(ids) < total):
            raise ValueError('Missing or duplicated PubMed search results')
    return ids


def select_paper(record, journal, source, start, end, url, rejected):
    paper = parse_pubmed_article(record)
    if not paper:
        raise ValueError(f"Cannot parse ESummary for PMID {record['uid']}")
    if not journal_matches(journal, paper):
        rejected[f"other_journal:{paper['journal']}"] += 1
        return None
    # An imputed first of the month or sortpubdate is not a publication day.
    field = 'epubdate' if record.get('epubdate') else 'pubdate'
    raw = (record.get(field) or '').strip()
    for fmt in ('%Y %b %d', '%Y %B %d', '%Y-%m-%d'):
        try:
            published = datetime.strptime(raw, fmt).date()
            break
        except ValueError:
            continue
    else:
        rejected['unknown_date'] += 1
        return None
    if not start <= published <= end:
        rejected['outside_window'] += 1
        return None
    paper.update(source=source, query_journal=journal, date=published.isoformat(),
                 date_evidence={'field': 'PubMed ESummary ' + field, 'value': published.isoformat(),
                                'source_value': raw, 'source_url': url, 'pmid': paper['pmid']})
    return paper


def collect_week(start, end, cache, replay=False):
    rows, audits = [], []
    for journal, source in JOURNALS.items():
        query = f'{journal}[journal] AND {start:%Y/%m/%d}:{end:%Y/%m/%d}[PDAT]'
        audit = {'source': source, 'query': query, 'pages': [], 'rejected': Counter(),
                 'complete_pagination': False, 'retrieved_summaries': 0}
        audits.append(audit)
        try:
            ids = search_ids(audit, cache, replay)
            found = []
            for offset in range(0, len(ids), 100):
                batch = ids[offset:offset + 100]
                page = {'endpoint': 'esummary', 'offset': offset, 'requested': len(batch)}
                audit['pages'].append(page)
                params = {'db': 'pubmed', 'id': ','.join(batch), 'retmode': 'json'}
                result = request_json('esummary', params, cache, replay, page)['result']
                page['returned'] = len(result['uids'])
                audit['retrieved_summaries'] += page['returned']
                if sorted(result['uids']) != sorted(batch):
                    raise ValueError('PubMed summary PMID set differs from the requested batch')
                for pmid in batch:
                    if result[pmid].get('uid') != pmid or result[pmid].get('error'):
                        raise ValueError(f'Invalid ESummary record for PMID {pmid}')
                    paper = select_paper(result[pmid], journal, source, start, end, page['url'], audit['rejected'])
                    if paper:
                        found.append(paper)
            audit.update(status='ok', accepted=len(found), complete_pagination=True)
            rows.extend(found)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            audit.update(status='failed', error=str(exc))
    return rows, audits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start-date', required=True, type=date.fromisoformat)
    parser.add_argument('--end-date', required=True, type=date.fromisoformat)
    parser.add_argument('--output-dir', required=True, type=Path)
    parser.add_argument('--replay-dir', type=Path)
    args = parser.parse_args()
    if args.end_date < args.start_date:
        parser.error('end-date precedes start-date')
    output = args.output_dir
    output.mkdir(parents=True, exist_ok=True)
    cache = (args.replay_dir or output) / 'pubmed_cache'
    if not args.replay_dir:
        cache.mkdir(exist_ok=True)
    rows, audits = collect_week(args.start_date, args.end_date, cache, bool(args.replay_dir))
    report = output / 'pubmed_full_audit.json'
    write_json(report, audits)
    failed = [item['query'] for item in audits if item['status'] == 'failed']
    if failed:
        raise SystemExit(f'{len(failed)} PubMed queries failed. See {report}')
    write_jsonl(output / 'pubmed_full.jsonl', rows)
    print(f"{len(audits)} PubMed queries, {sum(a['count'] for a in audits)} matches, {len(rows)} accepted")


if __name__ == '__main__':
    main()
