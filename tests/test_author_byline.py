import unittest
from unittest.mock import patch

from src.author_byline import author_line
from scripts.page_builder.markdown_render import markdown_to_html


@patch("src.author_byline.profiles", return_value={"0000-0002-1825-0097": ["Doe", 25, "archive"]})
class AuthorBylineTests(unittest.TestCase):
    def test_full_order_and_last_author(self, profiles):
        paper = dict(authors=["A", "B", "C", "D", "Doe"], author_details=[
            dict(name="Doe", orcid="https://orcid.org/0000-0002-1825-0097")])
        html = markdown_to_html(author_line(paper))
        self.assertIn("A, B, C, D, <strong title=", html)
        self.assertIn(">Doe</strong>", html)
        self.assertNotIn("et al.", html)

    def test_ambiguous_or_unverified_names(self, profiles):
        detail = dict(name="Doe", orcid="0000-0002-1825-0097")
        for names, details in [(["Doe", "Doe"], [detail]), (["Doe"], []),
                               (["Doe"], [detail, detail]), (["Other"], [dict(detail, name="Other")])]:
            self.assertEqual(author_line(dict(authors=names, author_details=details)),
                             "**作者**: " + ", ".join(names))

    def test_missing_and_fallback(self, profiles):
        self.assertIn("来源未提供署名", author_line({}))
        self.assertEqual(author_line({}, ["Team A", "Team B"]), "**作者**: Team A, Team B")
