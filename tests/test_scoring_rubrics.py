"""Offline tests for scoring prompts, response validation and recommendation thresholds."""
from dataclasses import asdict
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

from pydantic import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "LLM_eval"))
from call_API import ArticleProcess
from StructuredPrompt import (
    PromptGenerator, Response1, Response2NeuroReview, Response3, SCORING_CRITERIA,
    STAGE1_EXAMPLES, STAGE2_NEURO_EXAMPLE, STAGE3_EXAMPLES, select_scoring_rubric,
)
from util import Paper


class ScoringRubricTests(unittest.TestCase):
    def setUp(self):
        self.prompts = PromptGenerator()
        self.article = {"title": "A study", "abstract": "An example abstract. " * 5, "type": "Article"}

    def test_review_metadata_takes_precedence(self):
        for metadata, source in [
            ({"pub_types": ["Journal Article", "Review"]}, "pub_types"),
            ({"pub_types": ["research-article", "Systematic Review"]}, "pub_types"),
            ({"pub_types": ["Scoping Review"]}, "pub_types"),
            ({"type": "Review Article"}, "type"),
            ({"pubtype": "review-article"}, "pubtype"),
        ]:
            with self.subTest(metadata=metadata):
                paper = Paper.from_json(self.article | metadata)
                self.assertEqual(select_scoring_rubric(paper, STAGE1_EXAMPLES[0]), ("review", source))
        paper = Paper.from_json(self.article | {"pub_types": ["Journal Article"]})
        self.assertEqual(select_scoring_rubric(paper, STAGE1_EXAMPLES[0]), ("original", "model"))
        self.assertEqual(select_scoring_rubric(paper, STAGE1_EXAMPLES[-1]), ("review", "model"))

    def test_review_prompt_schema_and_calculation_use_same_dimensions(self):
        paper = Paper.from_json(self.article | {"pub_types": ["Review"]})
        for domain, keys in [
            ("核心域", ("breakthrough", "methodology", "evidence", "contribution", "accessibility")),
            ("域外高影响", ("Importance", "Transferability", "Timeliness", "Inspiration", "Accessibility")),
        ]:
            with self.subTest(domain=domain):
                prompt = self.prompts._stage2_strict_scoring(paper, {"domain": domain, "scoring_rubric": "original"})
                self.assertNotIn("按原创研究评分", prompt)
                self.assertIn(keys[2] + " 对应时效性", prompt)
                self.assertIn(keys[3] + " 对应指导性", prompt)
                for key, weight in zip(keys, (25, 25, 20, 20, 10)):
                    line = next(s for s in prompt.splitlines() if key + " 对应" in s)
                    self.assertIn(f"权重{weight}%", line)
                    scores = dict.fromkeys(keys, 0) | {key: 10}
                    self.assertEqual(self.prompts._recommendation_level(scores, domain, "review")[0], weight / 10)
        with self.assertRaises(ValidationError):
            Response2NeuroReview.model_validate(STAGE2_NEURO_EXAMPLE)

    def test_exact_weighted_seven_does_not_round_up_a_tier(self):
        scores = dict(breakthrough=7.4, methodology=6.8, evidence=6.5, contribution=7.0, accessibility=7.2)
        self.assertEqual(self.prompts._recommendation_level(scores, "核心域"), (7.0, "简要提及"))

    def test_distinct_versions_have_different_evaluation_ids(self):
        papers = [Paper.from_json(self.article | {"source": "arXiv", "arxiv_id": f"2611.28799v{n}"})
                  for n in (1, 2)]
        self.assertNotEqual(*map(self.prompts._generate_paper_id, papers))

    def test_strict_thresholds_for_all_four_rubrics(self):
        for (domain, rubric), criteria in SCORING_CRITERIA.items():
            low, middle = ("简要提及", "深度解读") if domain == "核心域" else ("不推送", "简要提及")
            for score, tier in [(6.99, low), (7, low), (7.01, middle), (8.99, middle), (9, middle), (9.01, "头条推荐")]:
                with self.subTest(domain=domain, rubric=rubric, score=score):
                    scores = {key: score for key, *_ in criteria}
                    self.assertEqual(self.prompts._recommendation_level(scores, domain, rubric), (score, tier))

    def test_offline_pipeline_reuses_original_keys_and_records_applied_rubric(self):
        # The same ratings must produce different totals and tiers. The model's
        # first-stage guess is intentionally contradicted by the PubMed label.
        ratings = dict(breakthrough=9, methodology=5, evidence=7, contribution=7, accessibility=7)
        for types, rubric, origin, total, tier in [
            (["Review"], "review", "pub_types", 7.0, "简要提及"),
            (["Journal Article"], "original", "model", 7.2, "深度解读"),
        ]:
            client = Mock(model="offline")

            def answer(system, prompt, schema):
                if schema is Response1:
                    return schema.model_validate(STAGE1_EXAMPLES[0])
                if schema is Response3:
                    return schema.model_validate(STAGE3_EXAMPLES[0])
                self.assertIn(f'"scoring_rubric": "{rubric}"', prompt)
                return schema.model_validate(STAGE2_NEURO_EXAMPLE | {"scores": ratings, "scoring_rubric": rubric})

            client.completion.side_effect = answer
            row = asdict(ArticleProcess(self.article | {"pub_types": types}).process(self.prompts, client))
            self.assertEqual((row["scoring_rubric"], row["rubric_source"]), (rubric, origin))
            self.assertEqual((row["total_score"], row["recommendation_tier"]), (total, tier))
            self.assertEqual(row["scores"], ratings)
            self.assertEqual(client.completion.call_count, 3)

    def test_limited_domain_still_skips_scoring(self):
        client = Mock(model="offline")
        client.completion.return_value = Response1.model_validate(STAGE1_EXAMPLES[2])
        row = ArticleProcess(self.article | {"pub_types": ["Review"]}).process(self.prompts, client)
        self.assertEqual((row.scoring_rubric, row.rubric_source), ("skipped", "domain"))
        self.assertEqual((row.total_score, row.recommendation_tier), (0.0, "不推送"))
        self.assertEqual(client.completion.call_count, 1)


if __name__ == "__main__":
    unittest.main()
