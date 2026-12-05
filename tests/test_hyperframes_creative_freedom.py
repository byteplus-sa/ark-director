import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/hyperframes"


def normalized(path: Path) -> str:
    return " ".join(path.read_text(encoding="utf-8").split()).lower()


class HyperframesCreativeFreedomTests(unittest.TestCase):
    def test_house_choices_do_not_override_brief_or_require_decoration(self):
        text = normalized(SKILL / "references/workspace-overlay.md")
        for phrase in (
            "tech, cinema, finance → dark",
            "one accent hue. same background across all scenes",
            "2-5 per scene",
            "a scene with 1 decorative is under-dressed",
            "all decoratives should have slow ambient",
        ):
            self.assertNotIn(phrase, text)
        for concept in ("brief", "optional", "sparse", "stillness", "brand"):
            self.assertIn(concept, text)

    def test_composition_and_motion_have_no_universal_aesthetic_quotas(self):
        for name in ("look.md", "motion.md"):
            with self.subTest(reference=name):
                text = normalized(SKILL / "references" / name)
                self.assertIn("workspace rules", text)
                self.assertIn("brief-led choices", text)
                self.assertIn("override conflicting upstream recipes", text)
        overlay = normalized(SKILL / "references/workspace-overlay.md")
        self.assertIn("no minimum number", overlay)
        self.assertIn("no universal hard-cut quota", overlay)
        self.assertIn("deliberate stillness", overlay)

    def test_expansion_and_beats_do_not_require_enrichment_or_motion(self):
        text = normalized(SKILL / "references/workspace-overlay.md")
        self.assertIn("a settled brief needs no forced alternatives or enrichment", text)
        self.assertIn("do not invent new scenes, copy or assets", text)
        for name in ("story.md", "spec.md"):
            reference = normalized(SKILL / "references" / name)
            self.assertIn("override conflicting upstream recipes", reference)

    def test_expansion_and_beats_preserve_intent_and_technical_safeguards(self):
        text = normalized(SKILL / "references/workspace-overlay.md")
        for concept in (
            "brief", "optional", "sparse", "stillness", "source scope",
            "locked brand", "readability", "seekable", "no minimum",
            "review and approval modes",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)

    def test_brand_locks_and_seekable_runtime_safeguards_remain(self):
        text = normalized(SKILL / "references/workspace-overlay.md")
        self.assertIn("font families and weights match", text)
        self.assertIn("no substitutions", text)
        self.assertIn("locked brand tokens", text)
        self.assertNotIn("no per-scene color invention", text)
        runtime = text
        for concept in (
            "never overlap conflicting transform tweens",
            "no iframes for captured content",
            "seekable",
            "hyperframes alone controls `.clip` lifecycle",
        ):
            self.assertIn(concept, runtime)

    def test_local_overlay_is_discoverable_before_house_references(self):
        text = normalized(SKILL / "SKILL.md")
        self.assertIn("workspace overlay", text)
        self.assertLess(text.index("workspace-overlay.md"), text.index("## contract"))
        overlay = normalized(SKILL / "references/workspace-overlay.md")
        self.assertIn("re-vendoring", overlay)
        self.assertIn("not acceptance gates", overlay)

    def test_behavior_fixtures_cover_freedom_locks_and_missing_input(self):
        path = ROOT / "tests/fixtures/hyperframes_creative_freedom.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "not_run")
        cases = data["evals"]
        required = {
            "sparse_title", "maximalist", "bright_technology", "dark_food",
            "brand_locked", "missing_spec", "palette_transition", "still_multiscene",
        }
        self.assertEqual(required, {case["id"] for case in cases})
        for case in cases:
            self.assertTrue(case["prompt"].strip())
            self.assertGreaterEqual(len(case["expectations"]), 3)
            self.assertNotIn("observed_result", case)


if __name__ == "__main__":
    unittest.main()
