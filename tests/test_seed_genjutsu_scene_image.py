import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-genjutsu"


def guidance(name):
    return " ".join((BUNDLE / name).read_text().split())


class CharacterSceneImageTests(unittest.TestCase):
    def test_character_scene_stage_is_discoverable_and_default_on_not_universal(self):
        self.assertIn("references/scene-image.md", guidance("SKILL.md"))
        self.assertIn("scene-image.md", guidance("references/object-swap.md"))
        text = guidance("references/scene-image.md")
        for term in ("character-class object swaps only", "default-on",
                     "Explicit user off wins", "Outfit", "motion-recast", "Restyle",
                     "visual-reference.md", "not this character recipe or order",
                     "location swaps and VFX remain unchanged"):
            self.assertIn(term, text)

    def test_missing_or_unavailable_inputs_do_not_silently_disable_the_stage(self):
        text = guidance("references/scene-image.md")
        for term in ("dola-seedream-5-5-261028", "no silent downgrade",
                     "unresolved", "no paid capability probes",
                     "before any dependent generation", "simultaneous",
                     "total image count", "model pins"):
            self.assertIn(term, text)

    def test_frame_lineage_is_measured_and_board_derived_inputs_remain_forbidden(self):
        text = guidance("references/scene-image.md")
        for term in ("measured timestamp", "source_sha256", "frame_sha256",
                     "PTS", "time_base", "decoded frame", "board-origin",
                     "No SAM", "original video and audio unchanged"):
            self.assertIn(term, text)

    def test_stage_one_role_order_and_target_anatomy_are_explicit(self):
        text = guidance("references/scene-image.md")
        for term in ("Image1 | Approved individual character view",
                     "Image2 | Actual full source frame",
                     "body proportions and clothing win",
                     "keep source clothing", "contacts", "occlusions",
                     "uniform overall scale"):
            self.assertIn(term, text)

    def test_scene_still_never_overrides_source_motion_or_target_identity(self):
        text = guidance("references/scene-image.md")
        for term in ("@Video1 | Original source video",
                     "@Image1 | Same approved character view",
                     "@Image2 | Selected generated scene still",
                     "Scene appearance only", "not downstream @Image2",
                     "first_frame", "frozen pose", "PENDING"):
            self.assertIn(term, text)
        templates = guidance("references/swap-templates.md")
        self.assertIn("Scene Appearance Role", templates)
        self.assertIn("Explicit off", templates)
        self.assertIn("Do not retain any scene dependency or slot", templates)

    def test_default_on_does_not_authorize_generation_in_writing_or_analysis_scope(self):
        text = guidance("references/scene-image.md")
        for term in ("Default-on is not authorization", "two-stage prompt handoff",
                     "No uploads", "no generation", "Analysis-only",
                     "permission to skip", "no frame extraction"):
            self.assertIn(term, text)

    def test_authorized_image_stage_uses_existing_review_registry_and_selection(self):
        text = guidance("references/scene-image.md")
        for term in ("review_mode", "approval_mode", "before submission",
                     "Register", "acknowledged", "ambiguous acceptance",
                     "matching selected scene", "invalidate downstream",
                     "native Draft", "Provider success"):
            self.assertIn(term, text)
        self.assertIn("scene-image.md", guidance("references/execution.md"))
        self.assertIn("scene-image.md", guidance("references/recast-and-variants.md"))

    def test_adaptation_caller_and_routing_expose_character_preparation(self):
        for relative in (".agents/skills/template-factory/SKILL.md",
                         ".agents/contracts/routing.md"):
            with self.subTest(relative=relative):
                text = (ROOT / relative).read_text()
                self.assertIn("scene-image.md", text)
                self.assertIn("default-on", text)

    def test_regression_evals_cover_default_optout_and_failure_boundaries(self):
        cases = json.loads((BUNDLE / "evals/evals.json").read_text())["evals"]
        identifiers = {case["id"] for case in cases}
        self.assertTrue({
            "scene-image-default", "scene-image-off", "scene-image-missing",
            "scene-image-unsupported", "scene-image-wardrobe",
            "scene-image-noncharacter", "scene-image-reuse",
        }.issubset(identifiers))


if __name__ == "__main__":
    unittest.main()
