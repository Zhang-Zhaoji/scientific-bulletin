"""Historical checkpoints can be stale. A new batch must match the requested papers."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from src.evaluation_cache import evaluation_signature, load_evaluations
from src.paper_identity import paper_key
from src.weekly_io import write_json


class EvaluationCacheTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory(dir='tmps')
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'attempt.json'
        source = dict(title='Sample', doi='10.123/test', date='2026-12-06', journal='Neuron')
        signed = evaluation_signature(source, 'offline', 'v1')
        self.expected = {paper_key(source): signed}
        self.row = dict(paper=dict(source, raw_data=source), model_used='offline', evaluation_signature=signed)

    def test_fresh_output_rejects_invalid_records(self):
        for rows, reason in [
            ([self.row | dict(evaluation_signature='old')], 'Stale'),
            ([self.row | dict(paper=dict(doi='10.123/other'))], 'unexpected'),
            ([self.row, self.row], 'Duplicate'),
        ]:
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                write_json(self.path, rows)
                load_evaluations([self.path], self.expected, 'offline', 'v1', strict=True)

    def test_prefer_signed_final_and_skip_incomplete_checkpoint(self):
        broken = self.path.with_name('broken.json')
        final = self.path.with_name('final.json')
        broken.write_text('[', encoding='utf-8')
        write_json(self.path, [self.row | dict(total_score=5)])
        write_json(final, [self.row | dict(total_score=8)])
        rows, skipped = load_evaluations([self.path, broken, final], self.expected, 'offline', 'v1')
        self.assertEqual(skipped, {'incomplete_files': 1})
        self.assertEqual(rows[paper_key(self.row['paper'])]['total_score'], 8)
