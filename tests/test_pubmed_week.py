"""Offline PubMed weekly fetch tests. The real archive is not needed."""
from datetime import date
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import fetch_bulletin_pubmed as weekly

START, END = date(2026, 12, 6), date(2026, 12, 12)


def search(ids, total=None, offset=0):
    return {'esearchresult': {'count': str(len(ids) if total is None else total),
                              'retstart': str(offset), 'idlist': ids}}


def summary(ids):
    result = {'uids': ids}
    for pmid in ids:
        result[pmid] = {'uid': pmid, 'title': 'Example', 'fulljournalname': 'Cell reports',
                        'epubdate': '2026 Dec 6', 'pubdate': '2027 Jan 1'}
    return {'result': result}


@patch.dict(weekly.JOURNALS, {'Cell Reports': 'Cell Reports'}, clear=True)
class PubmedWeekTests(unittest.TestCase):
    def collect(self, *responses):
        def request(endpoint, params, cache, replay, page):
            page['url'] = endpoint
            return next(iterator)
        iterator = iter(responses)
        with patch.object(weekly, 'request_json', request):
            rows, audits = weekly.collect_week(START, END, None, replay=True)
        return rows, audits[0]

    def test_boundaries_journal_and_publication_evidence(self):
        ids = ['1', '2', '3', '4', '5', '6']
        batch = summary(ids)
        records = batch['result']
        records['2'].update(epubdate='', pubdate='2026 Dec 12')
        records['3'].update(fulljournalname='Cell reports. Medicine')
        records['4'].update(epubdate='2026 Dec 5', pubdate='2026 Dec 9')
        records['5'].update(epubdate='', pubdate='2026 Dec')
        records['6'].update(epubdate='', pubdate='', sortpubdate='2026 Dec 8')
        rows, audit = self.collect(search(ids), batch)
        self.assertEqual([p['date'] for p in rows], ['2026-12-06', '2026-12-12'])
        self.assertEqual(rows[0]['date_evidence']['field'], 'PubMed ESummary epubdate')
        self.assertEqual(rows[1]['date_evidence']['source_value'], '2026 Dec 12')
        self.assertEqual(rows[1]['date_evidence']['source_url'], 'esummary')
        self.assertEqual(rows[1]['query_journal'], 'Cell Reports')
        self.assertEqual(audit['rejected'], {'other_journal:Cell reports. Medicine': 1,
                                             'outside_window': 1, 'unknown_date': 2})

    def test_short_search_pages_and_multiple_summary_batches(self):
        ids = [str(n) for n in range(101)]
        rows, audit = self.collect(search(ids[:80], 101), search(ids[80:], 101, 80),
                                   summary(ids[:100]), summary(ids[100:]))
        self.assertEqual(len(rows), 101)
        self.assertTrue(audit['complete_pagination'])
        self.assertEqual([p['offset'] for p in audit['pages']], [0, 80, 0, 100])

    def test_truncation_duplicates_wrong_pmids_and_query_errors_fail_closed(self):
        cases = [(search([], 2),), (search(['1', '1']),),
                 (search(['1']), summary(['2'])), (search(['1']), summary([])),
                 ({'esearchresult': {'errorlist': {'phrasesnotfound': ['bad query']}}},),
                 ({'esearchresult': []},)]
        for case in cases:
            with self.subTest(case=case):
                rows, audit = self.collect(*case)
                self.assertFalse(rows)
                self.assertEqual(audit['status'], 'failed')
                self.assertFalse(audit['complete_pagination'])
                self.assertIn('error', audit)
        self.assertEqual(self.collect(search([]))[1]['status'], 'ok')

    def test_cache_miss_never_uses_network_or_replaces_existing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'pubmed_full.jsonl'
            output.write_text('prior', encoding='utf-8')
            args = ['fetch_bulletin_pubmed.py', '--start-date', str(START), '--end-date', str(END),
                    '--output-dir', tmp, '--replay-dir', tmp]
            with patch.object(sys, 'argv', args), patch.object(weekly, 'cached_get') as get:
                with self.assertRaises(SystemExit):
                    weekly.main()
                get.assert_not_called()
            self.assertEqual(output.read_text('utf-8'), 'prior')
            audit = json.loads((Path(tmp) / 'pubmed_full_audit.json').read_text('utf-8'))
            self.assertEqual(audit[0]['status'], 'failed')
            self.assertIn('url', audit[0]['pages'][0])


if __name__ == '__main__':
    unittest.main()
