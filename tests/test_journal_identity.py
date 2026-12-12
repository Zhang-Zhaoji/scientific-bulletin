"""Offline regression tests for journal identity in the weekly pipeline."""
from datetime import date
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'LLM_eval'))
from util import Paper
from src import crawler_pubmed
from src.journal_identity import journal_matches, journal_mismatch, publication_journal
from scripts import supplement_bulletin_sources as supplements
from sql_scripts.build_sqlite import parse_work_details


class JournalIdentityTests(unittest.TestCase):
    def test_overwritten_query_source_does_not_change_publication(self):
        paper = crawler_pubmed.parse_pubmed_article({
            'uid': '43166476', 'title': 'Fixture',
            'fulljournalname': 'Cell reports. Medicine', 'source': 'Cell Rep Med',
        })
        paper['source'] = 'Cell Reports'
        self.assertEqual(paper['retrieval_source'], 'PubMed ESummary')
        self.assertEqual(paper['journal_abbreviation'], 'Cell Rep Med')
        self.assertTrue(journal_mismatch(paper))
        self.assertEqual(Paper.from_json(paper).journal, 'Cell Reports Medicine')
        article, *_ = parse_work_details(paper, {'domain': '域外局限'})
        self.assertEqual(article['journal'], 'Cell Reports Medicine')
        self.assertEqual(paper['journal'], 'Cell reports. Medicine')
        self.assertEqual(paper['source'], 'Cell Reports')

    def test_legacy_records_and_preprints(self):
        self.assertTrue(journal_mismatch({'source': 'Cell Reports', 'journal': 'Cell reports. Physical science'}))
        self.assertFalse(journal_mismatch({'source': 'PLOS', 'journal': 'PLoS computational biology'}))
        self.assertTrue(journal_mismatch({'source': 'PLOS', 'query_journal': 'PLoS One',
                                          'journal': 'PLoS computational biology'}))
        self.assertEqual(publication_journal({'source': 'PLOS', 'journal': 'PLoS Biol'}), 'PLOS Biology')
        self.assertEqual(publication_journal({'source': 'Science + Europe PMC', 'journal': ''}), 'Science')
        self.assertEqual(publication_journal({'source': 'arXiv', 'journal_ref': 'Science'}), 'arXiv')
        self.assertFalse(journal_mismatch({'source': 'Nature'}))
        self.assertFalse(journal_matches('Cell Reports', {'source': 'Cell Reports'}))

    def test_full_titles_and_medline_abbreviations(self):
        for query, title in (
            ('Science', 'Science (New York, N.Y.)'),
            ('Brain', 'Brain : a journal of neurology'),
            ('Curr Biol', 'Current biology : CB'),
            ('J Neurosci', 'The Journal of neuroscience : the official journal of the Society for Neuroscience'),
            ('Proc Natl Acad Sci U S A', 'Proceedings of the National Academy of Sciences of the United States of America'),
            ('Cell Reports', 'Cell Rep'),
            ('Trends Neurosci', 'Trends in neurosciences'),
            ('PLoS Comput Biol', 'PLoS computational biology'),
        ):
            with self.subTest(query=query):
                self.assertTrue(journal_matches(query, {'journal': title}))
        self.assertTrue(journal_matches('J Other', {'journal': 'Journal of Other', 'journal_abbreviation': 'J Other'}))
        self.assertFalse(journal_matches('Cell Reports', {'journal': 'Cell Reports', 'journal_abbreviation': 'Cell Rep Med'}))
        self.assertFalse(journal_matches('Science', {'journal': 'Science Advances'}))
        self.assertFalse(journal_matches('Cell Reports', {'journal': 'Cell Reports: Methods'}))

    def test_pubmed_fetch_filters_sibling_before_fetching_abstracts(self):
        rows = [
            {'journal': 'Cell reports', 'pmid': '1'},
            {'journal': 'Cell reports. Medicine', 'pmid': '2'},
            {'journal': 'Cell reports. Physical science', 'pmid': '3'},
        ]
        with patch.object(crawler_pubmed, 'search_pubmed', return_value=(['1', '2', '3'], 3)), \
             patch.object(crawler_pubmed, 'fetch_article_summaries', return_value=rows), \
             patch.object(crawler_pubmed, 'fetch_article_abstracts', return_value={}) as fetch:
            accepted = crawler_pubmed.fetch_articles_by_journal('Cell Reports', fetch_abstracts=True)
        self.assertEqual([paper['pmid'] for paper in accepted], ['1'])
        self.assertEqual(accepted[0]['query_journal'], 'Cell Reports')
        self.assertEqual(fetch.call_args.args[0], ['1'])

    def test_europe_pmc_preserves_query_and_rejects_sibling(self):
        day = date(2026, 12, 6)
        results = [
            {'title': 'Fixture', 'firstPublicationDate': day.isoformat(),
             'journalInfo': {'journal': {'title': title, 'medlineAbbreviation': abbrev}}}
            for title, abbrev in [('Cell reports', 'Cell Rep'), ('Cell reports. Medicine', 'Cell Rep Med')]
        ]
        response = json.dumps({'hitCount': 2, 'resultList': {'result': results}})
        with patch.object(supplements, 'cached_get', return_value=(response, 'fixture')):
            rows, audit = supplements.index_journal('Cell Reports', 'Cell Reports', day, day, None)
        self.assertEqual(audit['rejected'], {'other_journal:Cell reports. Medicine': 1})
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['query_journal'], 'Cell Reports')
        self.assertEqual(rows[0]['journal_abbreviation'], 'Cell Rep')


if __name__ == '__main__':
    unittest.main()
