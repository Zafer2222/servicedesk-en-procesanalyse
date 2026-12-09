import os
import unittest
from unittest.mock import patch

from portfolio import answer, browser_lookup, evaluate, review_brief


@patch.dict(os.environ, {"ANTHROPIC_API_KEY": "", "CLAUDE_MODEL": ""})
class PortfolioTests(unittest.TestCase):
    def test_known_question_has_source(self):
        result = answer("Hoe vraag ik een laptop aan?")
        self.assertEqual(result["source"], "IT-01")
        self.assertIn("vijf werkdagen", result["text"])

    def test_unknown_question_becomes_draft(self):
        self.assertEqual(answer("Hoe laat sluit de kantine?")["draft_ticket"]["status"], "draft")

    def test_evaluation_has_expected_matches_and_abstentions(self):
        report = evaluate()
        self.assertEqual(report["correct"], report["total"])
        self.assertEqual(report["total"], 6)

    def test_pipeline_combines_three_reviews(self):
        result = review_brief("Offertes overtypen uit gesprekken kost veel tijd")
        self.assertEqual(result["status"], "draft")
        self.assertEqual(set(result["specialists"]), {"process", "quality", "adoption"})

    def test_pipeline_routes_failed_review_to_human(self):
        with patch("portfolio.model", side_effect=TimeoutError):
            self.assertEqual(review_brief("Automatiseer offertes")["status"], "needs_review")

    def test_browser_lookup_reads_local_handbook(self):
        result = browser_lookup("Waar installeer ik de VPN?")
        self.assertEqual(result["visited"], ["handbook.html#IT-02"])
        self.assertIn("softwareportaal", result["excerpt"])

    def test_browser_lookup_stops_without_a_match(self):
        self.assertEqual(browser_lookup("Hoe laat sluit de kantine?")["visited"], [])
