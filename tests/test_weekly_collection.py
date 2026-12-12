"""Contracts shared by the legacy crawler and the dated assembly command."""
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts.assemble_bulletin_week import assemble, main
from src import main as crawler
from src.weekly_collection import load_historical_identifiers, merge_groups
from src.weekly_io import read_json, read_jsonl, write_jsonl

START = date(2026, 12, 6)
END = date(2026, 12, 12)
ROW = dict(title="Testing signals", doi="10.1/a", date=str(START), source="Neuron")


class WeeklyCollectionTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_merge_unbounded_groups_and_preserve_inputs(self):
        groups = [[dict(ROW, doi=f"10.1/{i}")] for i in range(18)]
        groups.append([dict(groups[0][0], pmid="1", abstract="a" * 80)])
        rows = merge_groups(groups)
        self.assertEqual(len(rows), 18)
        self.assertEqual(rows[0]["abstract"], "a" * 80)
        self.assertNotIn("pmid", groups[0][0])

    def test_decisions_require_evidence_matching_identity_and_title(self):
        evidence = dict(reason="outside window", source_url="https://example.org",
                        title="Signal<sub>A</sub>", pmid="1")
        row = dict(ROW, title="Signal(A)", pmid="1")
        keep = dict(ROW, doi="10.1/b")
        args = ({"index": [row, keep]}, START, END, None, {})
        self.assertEqual(assemble(*args, {"10.1/a": evidence})[0], [keep])
        for key in ("title", "pmid", "source_url", "reason"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "conflicting exclusion"):
                wrong = dict(evidence, **{key: "conflict" if key in ("title", "pmid") else ""})
                assemble(*args, {"10.1/a": wrong})

    def test_exclusion_applies_across_sources_and_only_to_withdrawn_version(self):
        preprint = dict(ROW, source="arXiv", arxiv_id="2612.12345v1", comment="Withdrawn: error")
        revision = dict(preprint, arxiv_id="2612.12345v2", comment="")
        groups = {"first": [ROW, preprint], "second": [dict(ROW, pub_types=["Letter"]), revision]}
        self.assertEqual(assemble(groups, START, END, None, {})[0], [revision])

    def test_rechecks_are_separate_and_other_publication_forms_retained(self):
        write_jsonl(self.root / "all_papers_2026-12-05_enriched_ror_refined.jsonl",
                    [dict(ROW, date="2026-12-03")])
        prior = {}
        history = load_historical_identifiers(self.root, before=START, prior_titles=prior)
        audit = {}
        preprint = dict(ROW, source="arXiv", arxiv_id="2612.12345v2")
        rows, _ = assemble({"x": [ROW, preprint]}, START, END, history, audit, prior_titles=prior)
        self.assertEqual(rows, [preprint])
        self.assertEqual(len(audit["same_title_candidates"]), 1)
        self.assertEqual(len(audit["historical_abstract_rechecks"]), 1)

    def test_inputs_cli_rejects_bad_dates_and_preserves_existing_results(self):
        source = self.root / "fixture.jsonl"
        args = ["--inputs", str(source), "--start-date", str(START), "--end-date", str(END),
                "--history-weeks", "0", "--output-dir", str(self.root)]
        write_jsonl(source, [dict(ROW, date="2026-12")])
        with self.assertRaisesRegex(ValueError, "out-of-range"):
            main(args)
        self.assertTrue((self.root / f"source_audit_{END}.failed.json").exists())
        write_jsonl(source, [dict(ROW, date="06 Dec 2026")])
        main(args)
        with self.assertRaises(FileExistsError):
            main(args)
        self.assertEqual(read_jsonl(self.root / f"all_papers_{END}.jsonl"), [ROW])

    def test_atomic_write_does_not_truncate_a_previous_batch(self):
        path = self.root / "test.jsonl"
        write_jsonl(path, [ROW])
        with self.assertRaises(TypeError):
            write_jsonl(path, [ROW, object()])
        self.assertEqual(read_jsonl(path), [ROW])
        self.assertEqual(list(self.root.iterdir()), [path])

    def test_original_flags_and_source_outputs(self):
        sources = {"arxiv": ("arXiv", lambda **kw: [ROW]), "cell": ("Cell", lambda: [ROW])}
        args = ["main.py", "--start-date", "2025-12-06", "--end-date", "2025-12-12",
                "--no-auto-enrich", "--output-dir", str(self.root)]
        record = dict(ROW, date="2025-12-09")
        sources["arxiv"] = ("arXiv", lambda **kw: [record, ROW])
        with patch.dict(crawler.SOURCES, sources, clear=True), patch.object(crawler, "OUTPUT_DATE", None):
            with patch("sys.argv", args + ["--arxiv-only", "--no-merge"]):
                crawler.main()
            self.assertEqual(read_jsonl(self.root / "arxiv_2025-12-12.jsonl"), [record])
            with patch("sys.argv", args + ["--skip-dedup"]):
                crawler.main()
            self.assertEqual(read_json(self.root / "summary_2025-12-12.json")["sources"]["cell"]["count"], 0)
            self.assertEqual(read_jsonl(self.root / "all_papers_2025-12-12.jsonl"), [record])

    def test_min_max_use_actual_dates(self):
        group = [dict(ROW, date="31 Oct 2026"), dict(ROW, date="01 Nov 2026")]
        dates = crawler.source_summary({"sample": group})["sample"]["date_range"]
        self.assertEqual(dates, {"min": "31 Oct 2026", "max": "01 Nov 2026"})
