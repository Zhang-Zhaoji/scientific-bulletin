"""Offline regression coverage for Atom first-submission and revision dates."""
from datetime import date, timedelta
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import fetch_bulletin_arxiv as weekly
import crawler_arxiv

START, END = date(2026, 12, 6), date(2026, 12, 12)


def entry(identifier='2611.28799v3', published='2026-11-21', updated='2026-12-10'):
    return f"""<entry xmlns="{weekly.NS['atom']}" xmlns:arxiv="{weekly.NS['arxiv']}">
    <id>http://arxiv.org/abs/{identifier}</id><title>Example paper</title>
    <published>{published}T19:00:00Z</published><updated>{updated}T20:00:00Z</updated>
    <arxiv:doi>10.1234/journal</arxiv:doi></entry>"""


def feed(*entries, offset=0, total=None):
    return f"""<feed xmlns="{weekly.NS['atom']}" xmlns:os="{weekly.NS['os']}">
    <os:startIndex>{offset}</os:startIndex><os:totalResults>{len(entries) if total is None else total}</os:totalResults>
    {''.join(entries)}</feed>""".encode()


def parsed(*args):
    return crawler_arxiv.parse_arxiv_entry(ET.fromstring(entry(*args)), weekly.NS)


class ArxivWeekTests(unittest.TestCase):
    def test_older_submission_after_day_twenty_uses_revision_date(self):
        paper = parsed()
        self.assertEqual(paper['date'], '2026-11-21')
        row = weekly.select_version(paper, START, END, 'updated')
        self.assertEqual(row['date'], '2026-12-10')
        self.assertEqual(row['first_submission_date'], '2026-11-21')
        self.assertEqual(row['date_evidence'], {'field': 'Atom updated', 'version': 3,
                         'value': '2026-12-10', 'source_url': 'https://arxiv.org/abs/2611.28799v3'})
        self.assertEqual(row['doi'], '')
        self.assertEqual(row['related_publication_doi'], '10.1234/journal')

    def test_both_boundaries_and_exclusions(self):
        for day in ('2026-12-06', '2026-12-12'):
            row = parsed('2610.12345v2', '2026-10-31', day)
            self.assertEqual(weekly.select_version(row, START, END, 'updated')['date'], day)
        for day in ('2026-12-05', '2026-12-13'):
            row = parsed('2610.12345v2', '2026-10-31', day)
            self.assertIsNone(weekly.select_version(row, START, END, 'updated'))
        row = parsed('2612.12345v2', '2026-12-06', '2026-12-12')
        self.assertIsNone(weekly.select_version(row, START, END, 'updated'))
        self.assertEqual(weekly.select_version(row, START, END, 'exact')['date'], '2026-12-12')
        # The latest abstract is from outside the interval. Never backdate it.
        row = parsed('2612.12345v2', '2026-12-06', '2026-12-13')
        self.assertIsNone(weekly.select_version(row, START, END, 'exact'))

    @patch.object(weekly, 'NEUROSCIENCE_CATEGORIES', ['q-bio.NC', 'q-bio.BM'])
    def test_cross_listing_preserves_different_ids_despite_equal_title(self):
        first = entry('2612.12345v1', '2026-12-06', '2026-12-06')
        audit = {}
        rows = weekly.collect_week(START, END, lambda page: feed(first) if '_exact_' in page['file']
                                   else feed(entry(), first), audit)
        self.assertEqual([p['arxiv_id'] for p in rows], ['2612.12345v1', '2611.28799v3'])
        self.assertEqual((audit['exact_unique'], audit['updated_unique']), (1, 1))
        self.assertEqual(len(audit['queries']), 4)
        self.assertIn('202612060000+TO+202612122359', audit['queries'][0]['pages'][0]['url'])

    def test_continue_across_start_day_ties_and_short_pages(self):
        responses = [
            feed(entry('2611.11111v2', '2026-11-25', '2026-12-06'), total=18),
            feed(entry('2611.11112v2', '2026-11-26', '2026-12-06'),
                 entry('2611.11113v2', '2026-11-27', '2026-12-05'), offset=1, total=18),
        ]
        pages = []
        rows = list(weekly.collect_category('q-bio.NC', 'updated', START, END,
                                            lambda page: responses.pop(0), pages))
        self.assertEqual([p['arxiv_id'] for p in rows], ['2611.11111v2', '2611.11112v2'])
        self.assertEqual([p['offset'] for p in pages], [0, 1])

    def test_incomplete_pagination_and_failed_parsing_are_not_zero_results(self):
        for payload in (feed(total=2), b'<broken', feed(entry('2612.12345', '2026-12-06'))):
            audit = {}
            with self.assertRaises((ValueError, ET.ParseError)):
                weekly.collect_week(START, END, lambda page: payload, audit)
            self.assertEqual(audit['status'], 'failed')
            self.assertEqual(audit['queries'][0]['status'], 'failed')

    def test_replay_rejects_cached_empty_query_for_different_dates(self):
        def load(page):
            page['replay'] = True
            return feed().replace(b'</feed>', b'<title>cat:q-bio.NC 202612010000 TO 202612052359</title></feed>')

        with self.assertRaisesRegex(ValueError, 'Archived arXiv query'):
            weekly.collect_week(START, END, load, {})

    @patch.object(crawler_arxiv.time, 'sleep')
    @patch.object(crawler_arxiv, 'fetch_arxiv_papers')
    def test_legacy_recent_filter_accepts_iso_and_sorts_dates(self, fetch, sleep):
        today = date.today()
        fetch.return_value = [
            {'arxiv_id': str(i), 'date': (today - timedelta(days=i)).isoformat()}
            for i in (31, 32, 0)
        ]
        rows = crawler_arxiv.fetch_recent_arxiv_papers(days=31, categories=['q-bio.NC'], fallback_if_empty=False)
        self.assertEqual([row['arxiv_id'] for row in rows], ['0', '31'])


if __name__ == '__main__':
    unittest.main()
