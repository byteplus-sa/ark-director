import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "seedance-character-sheet"
BUNDLE = ROOT / ".agents/skills" / NAME
SOURCE_COMMIT = "e1eeb7424762187f48e8d82470b7aa21f9892413"
EXPECTED_FILES = {
    "SKILL.md",
    "agents/openai.yaml",
    "evals/evals.json",
    "references/prompt-patterns.md",
    "references/review-and-handoff.md",
    "references/state-studies.md",
    "references/source-notes.md",
}
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import validate_workspace


def prose(relative="SKILL.md"):
    return " ".join((BUNDLE / relative).read_text().split())


class SeedanceCharacterSheetTests(unittest.TestCase):
    """Check shipped instruction contracts, not generated-media quality."""

    def test_bundle_is_complete_and_has_one_canonical_name(self):
        actual = {
            path.relative_to(BUNDLE).as_posix()
            for path in BUNDLE.rglob("*") if path.is_file()
        }
        self.assertEqual(actual, EXPECTED_FILES)
        self.assertFalse((ROOT / ".agents/skills/seedance-character-reference-video").exists())
        alias = ROOT / ".claude/skills" / NAME
        self.assertTrue(alias.is_symlink())
        self.assertEqual(alias.readlink().as_posix(), f"../../.agents/skills/{NAME}")
        self.assertEqual(alias.resolve(), BUNDLE.resolve())

    def test_metadata_and_ui_describe_a_small_prompt_only_leaf(self):
        metadata, findings = validate_workspace.validate_skill(BUNDLE / "SKILL.md")
        self.assertEqual(findings, [])
        self.assertLessEqual(len(metadata["description"]), 200)
        self.assertLess(len((BUNDLE / "SKILL.md").read_text().splitlines()), 250)
        self.assertEqual(set(metadata), {"name", "description"})
        self.assertNotRegex(metadata["description"], r": |[<>]|TODO")
        ui = validate_workspace.YAML(typ="safe").load(
            (BUNDLE / "agents/openai.yaml").read_text()
        )["interface"]
        self.assertIn(f"${NAME}", ui["default_prompt"])
        self.assertIn("prompt-only", ui["default_prompt"])
        self.assertIn("Do not generate", ui["default_prompt"])

    def test_local_reference_links_are_complete_and_portable(self):
        documents = list(BUNDLE.rglob("*.md"))
        portable = {path.relative_to(ROOT).as_posix() for path in BUNDLE.rglob("*")
                    if path.is_file()}
        self.assertEqual(validate_workspace.validate_links(ROOT, documents, portable), [])
        linked = set(re.findall(r"\]\((references/[^)]+)\)", (BUNDLE / "SKILL.md").read_text()))
        self.assertEqual(linked, {name for name in EXPECTED_FILES if name.startswith("references/")})
        for document in documents:
            with self.subTest(document=document.name):
                self.assertEqual(document.read_text().count("```") % 2, 0)
                self.assertTrue(document.read_text().isascii())
                self.assertNotRegex(document.read_text(), r"/(?:Users|home)/|asset://[a-z0-9]")

    def test_scope_excludes_execution_and_keeps_experimental_states_opt_in(self):
        text = prose()
        for requirement in (
            "Do not invoke tools, sibling skills or subagents",
            "extract frames, upload, register assets",
            "Prompt-only writing needs no credentials",
            "`state-study` (experimental)",
            "No automatic acting, speech, outfit change",
            "Voice is opt-in",
            "Native sound remains sufficient unchanged",
            "unknown controls block execution, not writing",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_identity_coverage_and_performance_contracts_are_distinct(self):
        text = prose()
        for requirement in (
            "Unseen surfaces are proposed design, not recovered ground truth",
            "Do not animate a headless cleanup derivative",
            "stationary camera",
            "camera orbit around a stationary subject",
            "preserving anatomical sides",
            "360-degree turn covers azimuth",
            "Mood-only requests permit a provisional cue study",
            "`acting.plan_bound`",
            "neutral geometric turn needs no invented acting task",
            "Keep exact speech, language, register and pauses",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)
        patterns = prose("references/prompt-patterns.md")
        self.assertIn("four-finger hands", patterns)
        self.assertIn("cel-shaded", patterns)
        self.assertIn("No turn is requested", patterns)

    def test_exact_model_draft_and_studio_boundaries_remain_explicit(self):
        text = prose()
        for requirement in (
            "dreamina-seedance-2-5-260628",
            "dreamina-seedance-2-5-premium-260915",
            '`resolution: "480p"`',
            "`draft: true`",
            "Other exact bindings need their verified execution profile",
            "caller registers prepared operations before submission",
            "Do not put MP4 in an image-only `selected_variant`",
            "A video card is not automatically a managed Virtual Portrait",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_review_and_state_lineage_do_not_fabricate_evidence(self):
        review = prose("references/review-and-handoff.md")
        state = prose("references/state-studies.md")
        for requirement in (
            "sampled front/back frames alone do not prove",
            "an audio stream is not proof",
            "dependent reviews must be revalidated",
            "not improved generated identity or acting",
            "verifies active status",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, review)
        for requirement in (
            "not one ambiguous downstream identity input",
            "Do not invent timestamp-addressable input controls",
            "exact decoded frame index or presentation timestamp",
            "its audio and independent tails unchanged",
            "cannot remove that planning origin",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, state)

    def test_behavioral_evaluations_are_unique_and_nonempty(self):
        path = BUNDLE / "evals/evals.json"
        document = json.loads(path.read_text())
        self.assertEqual(document["skill_name"], NAME)
        cases = validate_workspace.load_evaluations(path)
        self.assertEqual({case["id"] for case in cases}, set(range(1, 17)))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["expected_output"].strip())
                self.assertEqual(case["files"], [])
                self.assertGreaterEqual(len(case["assertions"]), 3)
                self.assertTrue(all(isinstance(item, str) and item.strip()
                                    for item in case["assertions"]))
                self.assertNotIn("observed_decisions", case)
        self.assertIn("renumbered", cases[6]["expected_output"])
        self.assertIn("unresolved", cases[7]["expected_output"])
        self.assertIn("Studio", cases[11]["expected_output"])

    def test_catalog_lock_and_integrity_cover_only_the_installed_bundle(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"][NAME]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"][NAME]
        inventory = json.loads((ROOT / ".agents/catalog/integrity.json").read_text())["files"]
        metadata, _ = validate_workspace.validate_skill(BUNDLE / "SKILL.md")
        self.assertEqual(catalog["kind"], "leaf")
        self.assertEqual(catalog["dependencies"], [])
        self.assertEqual(catalog["description"], metadata["description"])
        self.assertEqual(catalog["source_revision"], SOURCE_COMMIT)
        self.assertEqual(lock["sourceType"], "local")
        self.assertEqual(lock["skillPath"], f".agents/skills/{NAME}/SKILL.md")
        self.assertIn("Independently authored", lock["sourceNotes"])
        self.assertIn(SOURCE_COMMIT, lock["sourceNotes"])
        self.assertIn("Copied verbatim from Cinema", lock["sourceNotes"])
        digest = hashlib.sha256((BUNDLE / "SKILL.md").read_bytes()).hexdigest()
        self.assertEqual(lock["computedHash"], digest)
        self.assertEqual(catalog["upstream_hash"], digest)
        for relative in EXPECTED_FILES:
            path = BUNDLE / relative
            self.assertEqual(inventory[path.relative_to(ROOT).as_posix()],
                             hashlib.sha256(path.read_bytes()).hexdigest(), relative)
        row = f'| **{NAME}** | {catalog["readme_summary"]} |'
        self.assertEqual((ROOT / "README.md").read_text().count(row), 1)

    def test_callers_route_without_replacing_static_design_or_adding_execution(self):
        for relative in ("AGENTS.md", ".agents/contracts/routing.md"):
            with self.subTest(path=relative):
                text = " ".join((ROOT / relative).read_text().split())
                self.assertIn(f"`{NAME}`", text)
                self.assertIn("prompt-only", text)
                self.assertIn("Static identity sheets retain `seedream-character-sheet`", text)
                self.assertIn("does not add Studio video canon support", text)
                self.assertIn("Do not put MP4 in an image-only `selected_variant`", text)


if __name__ == "__main__":
    unittest.main()
