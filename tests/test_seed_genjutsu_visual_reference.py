import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-genjutsu"


def guidance(relative):
    return " ".join((BUNDLE / relative).read_text().split())


def recast_review_item(number):
    checklist = (
        ROOT / ".agents/skills/prompt-review/references/checklist-seedance-edits.md"
    ).read_text().split("## Seedance 2.5 recast (motion transfer)\n", 1)[1]
    return " ".join(re.split(r"(?m)^\d+\. ", checklist)[number].split())


class VisualReferenceTests(unittest.TestCase):
    def test_restyle_and_motion_use_default_on_with_explicit_optout(self):
        text = guidance("references/visual-reference.md")
        for term in ("restyle", "motion-recast", "scene_image: on",
                     "default-on", "Explicit off", "words-only",
                     "no-image-generation", "invalid", "unresolved"):
            self.assertIn(term, text)

    def test_missing_user_image_uses_approved_brief_without_inventing_targets(self):
        text = guidance("references/visual-reference.md")
        for term in ("missing user image is not an opt-out",
                     "approved brief defines the look", "frame-only synthesis",
                     "canon locks", "ambiguous targets", "no guessing"):
            self.assertIn(term, text)

    def test_strict_recast_disposition_accepts_text_targets_but_requires_canon(self):
        text = recast_review_item(3)
        for term in ("exactly once", "approved text-defined incidental target",
                     "required canon", "unresolved", "removed", "background extra",
                     "per cut", "unlisted subject", "ambiguity", "CRITICAL"):
            self.assertIn(term, text)
        self.assertNotIn("mapped (to a reference)", text)

    def test_strict_recast_mapping_keeps_identity_and_scene_roles_separate(self):
        text = recast_review_item(4)
        for term in ("observable descriptors", "one approved target",
                     "selected identity views", "approved text/canon",
                     "no supplied target image", "appearance only",
                     "not an identity reference", "style", "location",
                     "one identity reference serving two subjects", "CRITICAL",
                     "only one of them", "references.ordered_bindings"):
            self.assertIn(term, text)
        self.assertNotIn("bound to one `@Image N`", text)

    def test_strict_recast_wardrobe_honors_named_locks_without_relaxing_counts(self):
        text = recast_review_item(5)
        for term in ("approved target references or text/canon",
                     "named source-clothing locks", "identity or anatomy",
                     "glasses", "jewellery", "hats", "bags",
                     "person count per cut", "count or density",
                     "no additional people", "MAJOR"):
            self.assertIn(term, text)
        self.assertNotIn("only the wardrobe and accessories in its reference", text)

    def test_strict_recast_motion_exclusions_honor_text_targets_and_clothing_locks(self):
        text = recast_review_item(1)
        for term in ("motion", "camera path", "cuts and timing",
                     "approved target references or text/canon",
                     "named source-clothing locks", "appearance exclusion",
                     "CRITICAL", "model.supported_mode"):
            self.assertIn(term, text)

    def test_image_and_video_orders_are_distinct_and_count_every_reference(self):
        text = guidance("references/visual-reference.md")
        for term in ("Image1 | Actual unmodified full source frame",
                     "Image2+ | Optional supplied references",
                     "@Image1..N | Supplied selected references",
                     "@ImageN+1 | Selected generated full-scene still",
                     "no supplied refs", "generated still is @Image1",
                     "raw source frame is not automatically included downstream",
                     "1 + N", "N + 1"):
            self.assertIn(term, text)

    def test_source_lineage_and_full_combinations_precede_dependent_generation(self):
        text = guidance("references/visual-reference.md")
        for term in ("source_sha256", "frame_sha256", "measured timestamp",
                     "frame_index", "PTS", "time_base", "board-origin",
                     "before dependent assets", "dola-seedream-5-5-261028",
                     "explicit image and video pins", "schema revision",
                     "unsupported", "no silent downgrade", "No SAM"):
            self.assertIn(term, text)

    def test_medium_mapping_anatomy_and_motion_authority_are_explicit(self):
        text = guidance("references/visual-reference.md")
        for term in ("same people, place and layout", "style only",
                     "per-subject mapping", "target anatomy and wardrobe",
                     "uniform overall scale", "contacts", "occlusions",
                     "donor identity", "not a first_frame", "cannot freeze",
                     "original video", "audio unchanged"):
            self.assertIn(term, text)

    def test_prompt_scope_and_selected_reuse_do_not_authorize_or_duplicate_generation(self):
        text = guidance("references/visual-reference.md")
        for term in ("Default-on is not authorization", "two prompt blocks",
                     "pending selected scene still", "no uploads",
                     "Analysis-only", "existing authorization",
                     "matching selected still", "Register", "ambiguous acceptance",
                     "Provider success is not selection", "new video Draft",
                     "mode", "brief", "roles", "output hash", "Retain historical"):
            self.assertIn(term, text)

    def test_mode_grammar_execution_and_callers_expose_enabled_stage(self):
        for relative in ("SKILL.md", "references/restyle.md",
                         "references/motion-recast.md", "references/restyle-grammar.md",
                         "references/recast-grammar.md", "references/restyle-qa.md",
                         "references/guards-and-failures.md", "references/execution.md",
                         "references/recast-and-variants.md"):
            with self.subTest(relative=relative):
                self.assertIn("visual-reference.md", guidance(relative))
        for relative in (".agents/contracts/routing.md",
                         ".agents/contracts/video-to-video-inputs.md",
                         ".agents/skills/template-factory/SKILL.md",
                         ".agents/skills/seedance-prompt/references/video-editing.md",
                         ".agents/skills/prompt-review/references/checklist-seedance-edits.md"):
            with self.subTest(relative=relative):
                self.assertIn("visual-reference.md", (ROOT / relative).read_text())

    def test_prior_evals_and_character_binding_order_are_preserved(self):
        path = BUNDLE / "evals/evals.json"
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         "1a309bd066d4927ef30e1c2c2652dee049459cdde7706a413cda845aca89088b")
        text = guidance("references/scene-image.md")
        self.assertIn("Image1 | Approved individual character view", text)
        self.assertIn("Image2 | Actual full source frame", text)
        self.assertIn("visual-reference.md", text)

    def test_new_evals_cover_both_modes_defaults_off_failures_and_stale_state(self):
        cases = json.loads((BUNDLE / "evals/visual-reference.json").read_text())["evals"]
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for mode in ("restyle", "motion-recast"):
            self.assertTrue({"no-ref", "refs", "off", "missing", "unsupported",
                             "modelpin", "stale", "candidate"} <= {
                                 case["scenario"] for case in cases if case["mode"] == mode
                             })
        for case in cases:
            self.assertEqual(case["files"], [])
            self.assertGreaterEqual(len(case["assertions"]), 3)


if __name__ == "__main__":
    unittest.main()
