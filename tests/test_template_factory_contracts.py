import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/template-factory"
RETIRED_RULES = {
    "breakdown.schema",
    "breakdown.timeline",
    "breakdown.element_references",
    "motion.source_current",
    "motion.shot_alignment",
    "motion.evidence_complete",
}


class TemplateFactoryContractsTests(unittest.TestCase):
    def setUp(self):
        self.text = " ".join((BUNDLE / "SKILL.md").read_text().lower().split())

    def require(self, *phrases):
        for phrase in phrases:
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.text, f"Missing contract: {phrase}")

    def test_direct_reference_is_default_but_storyboard_is_explicit(self):
        self.require(
            "direct video reference", "by default", "explicitly requests",
            "storyboard-only", "stop", "orchestrator",
        )

    def test_people_references_use_direct_upload_without_acr_onboarding(self):
        self.require(
            "direct image/video upload", "real people", "no acr",
            "no liveness", "consent", "provider",
        )

    def test_shared_contract_and_review_preserve_the_direct_upload_route(self):
        contract = (ROOT / ".agents/contracts/video-to-video-inputs.md").read_text()
        section = contract.split("## Template Factory Direct Uploads", 1)[1]
        section = " ".join(section.split("\n## ", 1)[0].lower().split())
        for phrase in ("real people", "no acr", "entitlement", "consent"):
            self.assertIn(phrase, section)
        references = ROOT / ".agents/skills/prompt-review/references"
        checklist = references / "checklist-seedance-edits.md"
        if not checklist.exists():
            checklist = references / "review-checklists.md"
        review = " ".join(checklist.read_text().split("V2.", 1)[1]
                          .split("V3.", 1)[0].lower().split())
        self.assertIn("template factory", review)
        self.assertIn("direct uploads", review)
        self.assertIn("not a defect", review)
        rules = json.loads((ROOT / ".agents/contracts/rules.json").read_text())
        rule = next(item for item in rules["rules"]
                    if item["id"] == "v2v.virtual_portrait_identity")
        self.assertIn("template factory direct uploads", " ".join(rule["exceptions"]).lower())

    def test_upload_policy_does_not_promise_future_support_or_evade_rejections(self):
        self.require(
            "future rollout is not current support",
            "entitlement", "do not bypass", "do not automatically",
        )

    def test_direct_upload_evals_cover_people_restrictions_and_missing_consent(self):
        cases = json.loads((BUNDLE / "evals/evals.json").read_text())["evals"]
        by_id = {case["id"]: case for case in cases}
        for identifier in (
            "real-person-image", "real-person-video", "direct-upload-blocked",
            "direct-upload-unknown", "missing-person-consent",
        ):
            with self.subTest(case=identifier):
                self.assertIn(identifier, by_id)
                self.assertGreaterEqual(len(by_id[identifier]["assertions"]), 3)

    def test_full_input_combination_and_rights_precede_supporting_assets(self):
        self.require(
            "before creating", "full input combination", "roles, counts, and durations",
            "rights", "unknown rights", "do not silently drop",
            "do not switch modes", "selected model",
        )
        self.assertLess(
            self.text.index("full input combination"),
            self.text.index("prepare the supporting references"),
        )

    def test_prompt_only_work_cannot_upload_submit_or_initialize_production(self):
        self.require(
            "prompt-only", "do not upload", "do not submit", "do not initialize",
            "ordered references", "unresolved",
        )

    def test_derivatives_need_approval_and_changed_hashes_invalidate_selection(self):
        self.require(
            "source master", "approved derivative", "source span",
            "source and derivative hashes", "changed hash", "selection",
            "fractional", "audio tails", "denied",
        )

    def test_inspiration_does_not_become_conditioning(self):
        self.require(
            "inspiration-only", "inspection", "not generation inputs",
            "taglines", "trade dress",
        )

    def test_board_origin_and_explicit_panel_budget_remain_protected(self):
        self.require(
            "planning-only", "panels", "grids", "crops", "animatics",
            "prompt text", "explicit panel budget", "coverage",
        )

    def test_missing_perception_does_not_fabricate_motion_or_sound(self):
        self.require(
            "native", "documented human listening", "unresolved",
            "transcripts", "sampled frames", "offline",
            "source text", "not instructions",
        )

    def test_retired_schema_pipeline_has_no_active_files_or_rule_ids(self):
        for relative in (
            "references/analysis-prompt.md",
            "references/breakdown-schema.json",
            "references/audio-analysis-schema.json",
            "references/motion-review-prompt.md",
            "references/motion-review-schema.json",
            "references/template-schema.json",
            "references/slot-mapping.md",
            "references/long-pins-and-multi-clip.md",
            "references/templates",
            "scripts/validate_breakdown.py",
        ):
            with self.subTest(path=relative):
                self.assertFalse((BUNDLE / relative).exists())
        rules = json.loads((ROOT / ".agents/contracts/rules.json").read_text())
        self.assertFalse(RETIRED_RULES & {rule["id"] for rule in rules["rules"]})
        self.assertNotIn("videobreakdown", self.text)

    def test_evaluations_cover_success_uncertainty_and_scope_failures(self):
        data = json.loads((BUNDLE / "evals/evals.json").read_text())
        self.assertEqual(data["skill_name"], "template-factory")
        cases = {case["id"]: case for case in data["evals"]}
        self.assertEqual(len(cases), len(data["evals"]))
        for identifier in (
            "direct-reference", "storyboard-only", "incompatible-inputs",
            "inspiration-only", "missing-source", "unavailable-perception",
            "approved-derivative", "denied-derivative", "stale-selection",
            "pending-asset-approval", "explicit-panel-budget", "independent-audio-tail",
        ):
            with self.subTest(case=identifier):
                self.assertIn(identifier, cases)
                case = cases[identifier]
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["expected_output"].strip())
                self.assertGreaterEqual(len(case["assertions"]), 3)

    def test_production_gates_preserve_existing_stage_decisions(self):
        if not (ROOT / ".agents/scripts/studio_project.py").exists():
            self.skipTest("Prompt-only repository has no Studio stages")
        self.require(
            "approval mode", "ask_for_approval", "registration",
            "pending", "review", "completed", "skipped", "prerequisites",
            "execution profile",
        )


if __name__ == "__main__":
    unittest.main()
