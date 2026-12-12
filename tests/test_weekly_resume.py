"""Offline coverage for version-aware merging and weekly restart behavior."""
from contextlib import chdir
from datetime import date
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import process_bulletin_week as weekly
from scripts.finalize_bulletin_report import load_and_validate
from src.crawler_biorxiv import parse_biorxiv_paper
from src.evaluation_cache import evaluation_signature, reusable
from src.main import load_historical_identifiers, merge_papers
from src.paper_identity import paper_key


PAPER = dict(title="The same title", date="2026-12-06", doi="10.123/a",
             authors=["A"], abstract="abstract " * 10, source="Neuron")


def merge(rows, *history):
    return merge_papers(rows, *[[] for _ in range(14)], *history)


def result(paper, model="offline", revision="v1"):
    return dict(paper=dict(raw_data=paper, title=paper["title"], authors=paper["authors"],
                           journal=paper["source"], date=paper["date"], abstract=paper["abstract"]),
                model_used=model, total_score=6.7, recommendation_tier="简要提及",
                evaluation_signature=evaluation_signature(paper, model, revision))


class IdentityTests(unittest.TestCase):
    def test_same_title_and_journal_doi_do_not_collapse_preprints(self):
        v1 = PAPER | dict(source="arXiv", arxiv_id="2605.12345v1")
        v2 = v1 | dict(arxiv_id="2605.12345v2")
        other = PAPER | dict(doi="10.123/b")
        rows = merge([PAPER, other, v1, v2, v2, PAPER | dict(doi="https://doi.org/10.123/A")])
        self.assertEqual(rows, [PAPER, other, v1, v2])
        with self.assertRaisesRegex(ValueError, "conflicting versions"):
            paper_key(v2 | dict(version=1))

    def test_history_uses_issue_boundary_and_specific_version(self):
        v1 = PAPER | dict(source="arXiv", arxiv_id="2605.12345v1")
        v2 = v1 | dict(arxiv_id="2605.12345v2")
        with TemporaryDirectory(dir="tmps") as tmp:
            for day, row in [("05", v1), ("12", v2), ("19", PAPER)]:
                path = Path(tmp) / f"all_papers_2026-12-{day}_enriched_ror_refined.jsonl"
                path.write_text(json.dumps(row) + "\n", encoding="utf-8")
            history = load_historical_identifiers(tmp, max_weeks=1, before=date(2026, 12, 6))
            self.assertEqual(merge([v1, v2, PAPER], *history), [v2, PAPER])

    def test_conflicting_identifiers_stop_merge(self):
        with self.assertRaisesRegex(ValueError, "Conflicting DOI"):
            merge([PAPER | dict(pmid="1"), PAPER | dict(pmid="2")])

    def test_verified_biorxiv_postings_use_latest_in_week(self):
        v1 = parse_biorxiv_paper(PAPER | dict(authors="A", version="1"))
        v2 = parse_biorxiv_paper(PAPER | dict(authors="A", version="2", date="2026-12-08"))
        self.assertNotEqual(paper_key(v1), paper_key(v2))
        self.assertEqual(merge([v2, v1]), [v2])
        self.assertEqual(merge([v1, v2]), [v2])
        older = parse_biorxiv_paper(PAPER | dict(authors="A", version="3", date="2026-12-07"))
        with self.assertRaisesRegex(ValueError, "version order"):
            merge([older, v2])

    def test_cross_journal_result_not_accepted(self):
        row = PAPER | dict(source="Cell Reports", journal="Cell reports. Medicine")
        self.assertEqual(merge([row]), [])


class ResumeTests(unittest.TestCase):
    def test_any_model_input_or_rule_change_invalidates_result(self):
        row = result(PAPER)
        for changed in (dict(abstract="new"), dict(doi="10.123/c"), dict(pmid="7"),
                        dict(authors=["B"]), dict(pub_types=["Review"]), dict(journal="Brain"),
                        dict(title="New title"), dict(date="2026-12-07")):
            with self.subTest(changed=changed):
                p = PAPER | changed
                expected = {paper_key(p): evaluation_signature(p, "offline", "v1")}
                self.assertFalse(reusable(row, expected, "offline", "v1"))
        for model, revision in [("new", "v1"), ("offline", "v2")]:
            expected = {paper_key(PAPER): evaluation_signature(PAPER, model, revision)}
            self.assertFalse(reusable(row, expected, model, revision))

    def test_unsigned_results_and_removed_records_are_skipped(self):
        with TemporaryDirectory(dir="tmps") as tmp:
            path = Path(tmp) / "old.json"
            unsigned = result(PAPER)
            unsigned.pop("evaluation_signature")
            path.write_text(json.dumps([unsigned, result(PAPER | dict(doi="10.123/b"))]), "utf-8")
            expected = {paper_key(PAPER): evaluation_signature(PAPER, "offline", "v1")}
            valid, skipped = weekly.load_evaluations([path], expected, "offline", "v1", set())
            self.assertEqual(valid, {})
            self.assertEqual(skipped, dict(outside_corpus=1, stale_or_unsigned=1))

    def test_restarts_only_evaluate_changed_papers_and_preserve_last_complete_run(self):
        with TemporaryDirectory(dir="tmps") as tmp:
            root = Path(tmp).resolve()
            (root / "getfiles").mkdir()
            (root / "LLM_Results").mkdir()
            raw = root / "getfiles/all_papers_2026-12-12.jsonl"
            refined = raw.with_name(raw.stem + "_enriched_ror_refined.jsonl")
            final = root / "LLM_Results/LLM_results_20261212.json"
            pair = [PAPER, PAPER | dict(doi="10.123/b")]
            weekly.write_jsonl(raw, pair)
            batches = []

            def run(args, **kwargs):
                target = Path(args[args.index("-o") + 1])
                if "LLM_eval/main.py" in args:
                    papers = weekly.read_jsonl(Path(args[args.index("-i") + 1]))
                    batches.append([p["doi"] for p in papers])
                    weekly.write_json(target, [result(p) for p in papers])
                else:
                    weekly.write_jsonl(target, weekly.read_jsonl(raw))

            argv = ["week", "--start-date", "2026-12-06", "--date", "2026-12-12", "--model", "offline"]
            with (chdir(root), patch.object(weekly, "ROOT", root), patch("sys.argv", argv),
                  patch.object(weekly, "evaluation_revision", return_value="v1"),
                  patch.object(weekly.subprocess, "run", side_effect=run) as command):
                weekly.main()
                command.reset_mock()
                weekly.main()
                command.assert_not_called()
                pair[1] = pair[1] | dict(abstract="new evidence " * 10)
                weekly.write_jsonl(raw, pair)
                weekly.main()
                self.assertEqual(batches, [["10.123/a", "10.123/b"], ["10.123/b"]])
                load_and_validate(refined, final, date(2026, 12, 6), date(2026, 12, 12))
                before = final.read_bytes()
                weekly.write_jsonl(refined, [PAPER | dict(abstract="another"), pair[1]])
                command.side_effect = RuntimeError("offline")
                with self.assertRaisesRegex(RuntimeError, "offline"):
                    weekly.main()
                self.assertEqual(final.read_bytes(), before)
