import datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.weekly_maps import ASSETS, check_report, weekly_maps
from src.weekly_io import read_jsonl, write_json


class WeeklyMapTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.run = self.root / 'run'
        self.day = dt.date(2026, 12, 12)
        results = [
            {'domain': '核心域', 'total_score': 10, 'paper': {'raw_data': {
                'countries': ['USA', 'United States'], 'author_details': [{'ror_country': ['USA', 'Taiwan']}]}}},
            {'domain': '域外高影响', 'total_score': 5.5, 'paper': {'raw_data': {
                'author_details': [{'ror_country': 'United States'}]}}},
            {'domain': '域外局限', 'total_score': 1, 'paper': {'raw_data': {'countries': ['Canada']}}},
        ]
        write_json(self.root / 'LLM_Results/LLM_results_20261212.json', results)
        self.report = """### 🌍 国家/地区分布 TOP 10
| 1 | United States | 2 |
| 2 | Taiwan | 1 |
**地区计次合计**: 3 次；取得地区信息 2/2 篇
### 📊 评分分布
| 5-6 | 1 |
| 9-10 | 1 |
**总计**: 2 篇评分文章
"""
        (self.root / 'LLM_Results/report_20261212.md').write_text(self.report, encoding='utf-8')

    def test_stage_and_read_only_validation(self):
        audit = weekly_maps(self.day, self.run, root=self.root)
        self.assertEqual(audit['counts'], {'United States': 2, 'Taiwan': 1})
        self.assertEqual(audit['unmapped_counts'], {'Taiwan': 1})
        self.assertEqual(len(read_jsonl(self.run / 'geography_cohort.jsonl')), 2)
        self.assertFalse((self.root / ASSETS).exists())
        before = {p: p.stat().st_mtime_ns for p in self.run.rglob('*')}
        self.assertEqual(weekly_maps(self.day, self.run, root=self.root, validate_only=True), audit)
        self.assertEqual({p: p.stat().st_mtime_ns for p in self.run.rglob('*')}, before)
        pie = self.run / 'staged' / ASSETS / 'countryPie/2026-12-12_pie.html'
        pie.write_text(pie.read_text(encoding='utf-8').replace('United States', 'Canada'), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'chart series'):
            weekly_maps(self.day, self.run, root=self.root, validate_only=True)

    def test_report_must_match_both_tables(self):
        metadata = {'counts': {'United States': 2, 'Taiwan': 1}, 'located': 2, 'total': 2}
        for old, new in [('3 次', '4 次'), ('Taiwan', 'Canada'), ('9-10', '8-9')]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                check_report(self.report.replace(old, new), metadata, [('5-6', 1), ('9-10', 1)])
