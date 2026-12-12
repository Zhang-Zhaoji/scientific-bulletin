"""Identity reconciliation without touching the published database."""
import json
from pathlib import Path
import sqlite3
import sys
import unittest
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.update_bulletin_database import Importer, load_week


def pair(papers, evaluations):
    source, results = Mock(name='input'), Mock(name='results')
    source.read_text.return_value = '\n'.join(map(json.dumps, papers))
    results.read_text.return_value = json.dumps([
        {'paper': {'raw_data': item}, 'total_score': i, 'domain': '域外局限'}
        for i, item in enumerate(evaluations)])
    return load_week(source, results, '2026-12-12')


class WeeklyDatabaseIdentityTests(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(':memory:')
        self.addCleanup(self.conn.close)
        self.conn.execute('CREATE TABLE articles(id INTEGER PRIMARY KEY,title,doi,pmid,pub_date,score,url)')
        self.conn.executemany('INSERT INTO articles VALUES (?,?,?,?,?,?,?)', [
            (10655, 'First title', '10.1/test', '123', '2026-08-24', 5, None),
            (14632, 'First Title', '10.1/test', '123', '2026-10-07', 7, None),
            (14633, 'Other', '10.1/other', '456', '2026-10-07', 7, None),
            (14634, 'Other', '10.1/other', None, '2026-10-07', 7, 'https://arxiv.org/abs/2612.10000v1'),
        ])
        self.importer = Importer.__new__(Importer)
        self.importer.conn = self.conn

    def test_same_title_and_reordered_results(self):
        a = {'title': 'Same', 'doi': '10.1/a'}
        b = {'title': 'Same', 'doi': '10.1/b'}
        self.assertEqual([r['total_score'] for _, r in pair([a, b], [b, a])], [1, 0])
        for invalid in [dict(a, title='Other'), dict(a, pmid='123'), b]:
            with self.assertRaises(ValueError):
                pair([a], [invalid])

    def test_variant_id_uses_original_title_and_date(self):
        p = {'title': 'First Title', 'doi': 'https://doi.org/10.1/TEST', 'date': '2026-10-07'}
        row = self.importer.resolve_existing_article(p, recheck=True)
        self.assertEqual((row['id'], row['pub_date']), (14632, '2026-10-07'))
        for bad in [dict(p, pmid='456'), dict(p, date='2026-08-24'), dict(p, title='Unknown', date=None)]:
            with self.assertRaises(ValueError):
                self.importer.resolve_existing_article(bad, recheck=True)

    def test_distinct_ids_do_not_fall_back_to_title(self):
        for p in [{'title': 'Other', 'doi': '10.1/new'}, {'title': 'Other', 'pmid': '998'}]:
            self.assertIsNone(self.importer.resolve_existing_article(p, recheck=False))
        row = self.importer.resolve_existing_article({'title': 'Other', 'doi': '10.1/other'}, recheck=False)
        self.assertEqual(row['id'], 14633)

    def test_split_identifiers_cannot_be_reconciled_by_title(self):
        self.conn.execute("UPDATE articles SET pmid=NULL WHERE id=10655")
        self.conn.execute("UPDATE articles SET doi=NULL WHERE id=14632")
        with self.assertRaises(ValueError):
            self.importer.resolve_existing_article(
                {'title': 'First title', 'doi': '10.1/test', 'pmid': '123'}, recheck=True)

    def test_arxiv_versions_are_distinct_even_when_journal_doi_is_shared(self):
        v1, v2 = [{'title': 'Other', 'source': 'arXiv', 'doi': '10.1/other',
                   'url': f'https://arxiv.org/abs/2612.10000v{version}'} for version in (1, 2)]
        self.assertEqual(len(pair([v1, v2], [v2, v1])), 2)
        self.assertEqual(self.importer.resolve_existing_article(v1, recheck=False)['id'], 14634)
        self.assertIsNone(self.importer.resolve_existing_article(v2, recheck=False))


if __name__ == '__main__':
    unittest.main()
