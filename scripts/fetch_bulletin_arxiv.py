"""Fetch first submissions and visible updates of older arXiv papers for an inclusive interval.

Use --replay-dir with archived <category>_{exact,updated}_<offset>.xml files
to repeat a run offline. A failed or incomplete listing never replaces the JSONL.
"""
import argparse
from datetime import date
from pathlib import Path
import sys
import time
import xml.etree.ElementTree as ET

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.weekly_io import write_json, write_jsonl
sys.path.insert(0, str(ROOT / 'src'))
from crawler_arxiv import ARXIV_API_URL, ARXIV_HEADERS, NEUROSCIENCE_CATEGORIES, parse_arxiv_entry

NS = {'atom': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom',
      'os': 'http://a9.com/-/spec/opensearch/1.1/'}


def select_version(paper, start, end, mode):
    """Project the observed version, never pairing a new abstract with an earlier date."""
    published = date.fromisoformat(paper['first_submission_date'])
    version = paper['version']
    if not version or not paper['title'] or paper['title'] == 'No title':
        raise ValueError(f"Missing version or title for {paper['arxiv_id']!r}")
    if mode == 'updated':
        if published >= start or version == 1:
            return None
    elif not start <= published <= end:
        raise ValueError('Entry outside the submittedDate query')
    release = date.fromisoformat(paper['updated']) if version > 1 else published
    if release < published:
        raise ValueError(f"Version predates original submission: {paper['arxiv_id']}")
    if not start <= release <= end:
        return None

    url = f"https://arxiv.org/abs/{paper['arxiv_id']}"
    evidence = {'field': 'Atom updated' if version > 1 else 'Atom published',
                'value': release.isoformat(), 'version': version, 'source_url': url}
    # The Atom DOI, when present, identifies a related journal publication.
    return dict(paper, url=url, date=release.isoformat(), date_evidence=evidence,
                related_publication_doi=paper['doi'], doi='')


def page_loader(directory, replay):
    """Use one request clock for all categories and both query types."""
    last_call = None

    def load(page):
        nonlocal last_call
        path = directory / page['file']
        if replay:
            page['replay'] = True
            return path.read_bytes()
        if last_call is not None:
            time.sleep(max(0, 3 - (time.monotonic() - last_call)))
        last_call = time.monotonic()
        response = requests.get(page['url'], headers=ARXIV_HEADERS, timeout=40)
        page['http_status'] = response.status_code
        path.write_bytes(response.content)
        response.raise_for_status()
        return response.content

    return load


def collect_category(category, mode, start, end, load, pages):
    query = f'cat:{category}'
    if mode == 'exact':
        query += f' AND submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]'
    offset, total, previous_date = 0, None, None
    seen = set()
    while total is None or offset < total:
        params = {'search_query': query, 'start': offset, 'sortOrder': 'descending',
                  'sortBy': 'submittedDate' if mode == 'exact' else 'lastUpdatedDate',
                  'max_results': 200 if mode == 'exact' else 100}
        page = {'file': f'{category}_{mode}_{offset}.xml', 'offset': offset,
                'url': requests.Request('GET', ARXIV_API_URL, params=params).prepare().url}
        pages.append(page)
        feed = ET.fromstring(load(page))
        if page.get('replay'):
            # The archive filenames carry only category and offset, never the dates.
            title = feed.findtext('atom:title', '', NS)
            if f'cat:{category}' not in title or (mode == 'exact' and
                    f'{start:%Y%m%d}0000 TO {end:%Y%m%d}2359' not in title):
                raise ValueError('Archived arXiv query does not match the requested category or interval')
        page['feed_updated'] = feed.findtext('atom:updated', '', NS)
        entries = feed.findall('atom:entry', NS)
        declared = int(feed.findtext('os:totalResults', '', NS))
        index = int(feed.findtext('os:startIndex', '', NS))
        page.update(returned=len(entries), declared_total=declared, accepted=0)
        if index != offset or (total is not None and total != declared):
            raise ValueError('arXiv page offset or result count changed during pagination')
        total = declared
        if offset + len(entries) > total or (not entries and offset < total):
            raise ValueError('arXiv page does not match declared result count')
        if mode == 'updated' and entries:
            dates = [date.fromisoformat(entry.findtext('atom:updated', '', NS)[:10]) for entry in entries]
            if dates != sorted(dates, reverse=True) or (previous_date and dates[0] > previous_date):
                raise ValueError('arXiv lastUpdatedDate listing is out of order')
            previous_date = dates[-1]
            page.update(newest=dates[0].isoformat(), oldest=previous_date.isoformat())

        for entry in entries:
            paper = parse_arxiv_entry(entry, NS)
            if not paper or paper['arxiv_id'] in seen:
                raise ValueError('Failed to parse entry or repeated ID within arXiv query')
            seen.add(paper['arxiv_id'])
            row = select_version(paper, start, end, mode)
            if row is not None:
                page['accepted'] += 1
                yield row
            elif mode == 'exact':
                page.setdefault('latest_version_outside_interval', []).append(paper['arxiv_id'])
        offset += len(entries)
        # The updated feed is not date bounded. Include all ties on the first day.
        if previous_date and previous_date < start:
            break


def collect_week(start, end, load, audit):
    if end < start:
        raise ValueError('end-date precedes start-date')
    audit.update(date_range=[start.isoformat(), end.isoformat()], status='running', queries=[],
                 limitation='Atom exposes only the latest visible version. Older revisions can be hidden by later releases.')
    papers = {}
    for mode in ('exact', 'updated'):
        before = len(papers)
        for category in NEUROSCIENCE_CATEGORIES:
            query = {'category': category, 'mode': mode, 'pages': [], 'status': 'running'}
            audit['queries'].append(query)
            try:
                for row in collect_category(category, mode, start, end, load, query['pages']):
                    previous = papers.setdefault(row['arxiv_id'], row)
                    if previous != row:
                        raise ValueError(f"Conflicting snapshots for {row['arxiv_id']}")
            except Exception as exc:
                query.update(status='failed', error=str(exc))
                audit.update(status='failed')
                raise
            query['status'] = 'complete' if mode == 'exact' else 'complete_to_start'
        audit[mode + '_unique'] = len(papers) - before
    audit.update(status='complete', unique_versions=len(papers))
    return sorted(papers.values(), key=lambda p: (p['date'], p['arxiv_id']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start-date', type=date.fromisoformat, required=True)
    parser.add_argument('--end-date', type=date.fromisoformat, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--replay-dir', type=Path)
    args = parser.parse_args()
    if args.end_date < args.start_date:
        parser.error('end-date precedes start-date')
    output = args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    archive = args.replay_dir or output.with_suffix('.pages')
    if not args.replay_dir:
        archive.mkdir(exist_ok=True)
    audit = {'archive': str(archive)}
    try:
        rows = collect_week(args.start_date, args.end_date, page_loader(archive, bool(args.replay_dir)), audit)
        write_jsonl(output, rows)
    except Exception as exc:
        audit.update(status='failed', error=str(exc))
        raise
    finally:
        write_json(output.with_suffix('.audit.json'), audit)
    print(f"Saved {len(rows)} arXiv versions to {output} ({audit['updated_unique']} older submissions updated)")


if __name__ == '__main__':
    main()
