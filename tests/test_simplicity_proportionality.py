"""Static regressions for simplicity in ordinary engineering workflows."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SimplicityProportionalityTests(unittest.TestCase):
    def test_planning_prefers_subtraction_and_material_risk(self):
        plan = (ROOT / "prompts/engineering/plan-an-issue.md").read_text()
        for phrase in (
            "smallest credible path to the objective",
            "unnecessary components, dependencies and abstractions",
            "reuse, removal or a simpler design",
            "concrete material risks",
            "proportionate to those risks",
        ):
            self.assertIn(phrase, plan)

    def test_implementation_self_check_preserves_required_validation(self):
        implementation = (ROOT / "prompts/engineering/implement-an-approved-issue.md").read_text()
        for phrase in (
            "brief simplicity self-check",
            "remove material overengineering within scope",
            "required integration/manual validation",
            "proportionate to material risks",
            "reuse accepted evidence where its applicability remains established",
            "Do not weaken tests, assertions, thresholds, or checks",
            "security, confidentiality, authority, expenditure limits, data integrity and scientific validity",
        ):
            self.assertIn(phrase, implementation)

    def test_review_requires_only_material_corrections(self):
        review = (ROOT / "prompts/workflows/fresh-independent-review.md").read_text()
        for phrase in (
            "Treat material overengineering as a legitimate defect",
            "material avoidable cost, maintenance burden, risk or obstruction",
            "require material corrections only",
            "Minor simplification opportunities remain advisory",
            "without weakening mandatory checks or fresh independent adjudication",
        ):
            self.assertIn(phrase, review)

    def test_progression_prefers_qualified_routes_and_deterministic_checks(self):
        progression = (ROOT / "prompts/workflows/autonomous-progression.md").read_text()
        for phrase in (
            "reuse applicable accepted evidence and relevant curated procedures",
            "Retrieve canonical accepted premises/implementations",
            "check applicability and material invalidation before revalidation or owner questions",
            "lowest sufficient qualified model, reasoning effort and harness",
            "escalate for complexity, risk or inadequate progress",
            "Run existing deterministic checks for machine-checkable criteria before discretionary AI review",
            "preserve required independent review",
        ):
            self.assertIn(phrase, progression)

    def test_progression_applies_simplicity_without_a_new_gate(self):
        progression = (ROOT / "prompts/workflows/autonomous-progression.md").read_text()
        for phrase in (
            "reuse applicable accepted evidence",
            "smallest safe executable action",
            "Challenge unnecessary complexity",
            "check simplicity before completing implementation or bounded remediation",
            "least-cost sufficient authorised checks and negative paths",
            "do not extend scope after it is satisfied",
        ):
            self.assertIn(phrase, progression)


if __name__ == "__main__":
    unittest.main()
