import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.modes import ModeProfile, MODE_PROFILES, resolve_mode
from agentaudit.models import BudgetConfig


class ModeProfileTests(unittest.TestCase):
    def test_all_modes_resolve(self):
        for name in ["fast", "standard", "deep", "ci", "research", "manual"]:
            profile = resolve_mode(name)
            self.assertEqual(profile.name, name)

    def test_unknown_mode_raises(self):
        with self.assertRaises(ValueError):
            resolve_mode("nonexistent")

    def test_standard_budget_matches_legacy(self):
        profile = resolve_mode("standard")
        budget = profile.to_budget_config()
        self.assertEqual(budget.max_iterations_per_finding, 3)
        self.assertEqual(budget.max_total_iterations, 100)
        self.assertTrue(budget.enable_search)
        self.assertEqual(budget.search_mode, "beam")

    def test_fast_budget_matches_legacy(self):
        profile = resolve_mode("fast")
        budget = profile.to_budget_config()
        self.assertEqual(budget.max_iterations_per_finding, 0)
        self.assertEqual(budget.max_total_iterations, 0)
        self.assertFalse(budget.enable_search)
        self.assertEqual(budget.search_mode, "none")

    def test_deep_budget_matches_legacy(self):
        profile = resolve_mode("deep")
        budget = profile.to_budget_config()
        self.assertEqual(budget.max_iterations_per_finding, 5)
        self.assertEqual(budget.max_total_iterations, 200)
        self.assertTrue(budget.enable_search)
        self.assertEqual(budget.search_mode, "mcts")

    def test_research_budget_matches_legacy(self):
        profile = resolve_mode("research")
        budget = profile.to_budget_config()
        self.assertEqual(budget.max_iterations_per_finding, 8)
        self.assertEqual(budget.max_total_iterations, 500)
        self.assertTrue(budget.enable_search)
        self.assertEqual(budget.search_mode, "mcts")

    def test_ci_budget_matches_legacy(self):
        profile = resolve_mode("ci")
        budget = profile.to_budget_config()
        self.assertEqual(budget.max_iterations_per_finding, 0)
        self.assertEqual(budget.max_total_iterations, 0)
        self.assertFalse(budget.enable_search)
        self.assertEqual(budget.search_mode, "none")

    def test_manual_budget_matches_legacy(self):
        profile = resolve_mode("manual")
        budget = profile.to_budget_config()
        self.assertEqual(budget.max_iterations_per_finding, 3)
        self.assertEqual(budget.max_total_iterations, 100)
        self.assertTrue(budget.enable_search)
        self.assertEqual(budget.search_mode, "beam")

    def test_overrides_applied(self):
        profile = resolve_mode("standard")
        budget = profile.to_budget_config(iterations_override=10, total_override=500, search_override="mcts")
        self.assertEqual(budget.max_iterations_per_finding, 10)
        self.assertEqual(budget.max_total_iterations, 500)
        self.assertEqual(budget.search_mode, "mcts")

    def test_none_overrides_use_profile_defaults(self):
        profile = resolve_mode("standard")
        budget = profile.to_budget_config(iterations_override=None, total_override=None, search_override=None)
        self.assertEqual(budget.max_iterations_per_finding, 3)
        self.assertEqual(budget.max_total_iterations, 100)
        self.assertEqual(budget.search_mode, "beam")

    def test_deep_enables_rag_and_mcts(self):
        profile = resolve_mode("deep")
        self.assertTrue(profile.enable_rag)
        self.assertEqual(profile.default_search, "mcts")

    def test_research_enables_rag_and_reward_logging(self):
        profile = resolve_mode("research")
        self.assertTrue(profile.enable_rag)
        self.assertTrue(profile.log_rewards_jsonl)

    def test_ci_output_includes_sarif(self):
        profile = resolve_mode("ci")
        self.assertIn("sarif", profile.output_formats)

    def test_manual_is_interactive(self):
        profile = resolve_mode("manual")
        self.assertTrue(profile.interactive)

    def test_fast_disables_evidence_loop(self):
        profile = resolve_mode("fast")
        self.assertFalse(profile.enable_evidence_loop)

    def test_ci_disables_evidence_loop(self):
        profile = resolve_mode("ci")
        self.assertFalse(profile.enable_evidence_loop)


if __name__ == "__main__":
    unittest.main()
