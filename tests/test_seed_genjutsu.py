import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
BUNDLE = SKILLS / "seed-genjutsu"
RETIRED = (
    "seedance-object-swap",
    "seedance-motion-recast",
    "seedance-restyle",
    "seedance-vfx-prompt",
    "seedance-vfx-pipeline",
    "source-subject-map",
)
MODES = (
    "object-swap", "motion-recast", "restyle",
    "vfx-edit", "source-analysis", "execution",
)
EXAMPLES = (
    (
        "restyle-grammar", "restyle-example",
        "Worked example: terrace clip to claymation",
        "45e842f3b4e1aa156d8a90517e01482dd5cd5e128cf67e739bbe04007c964ede",
    ),
    (
        "recast-grammar", "recast-example",
        "Worked example: two dancers, new cast, new location",
        "d94fb4da35f74a3251299f123cb4dcefa597b485753e9c3b803f62ff376f7af6",
    ),
    (
        "swap-templates", "swap-example",
        "Worked example: hand-held can to product",
        "591f7cdf8882ad881021a9c59552a0fc9d1532592231a01c9e4f29ee073e9e79",
    ),
)


class SeedGenjutsuTests(unittest.TestCase):
    def test_one_entrypoint_replaces_the_registered_transformation_family(self):
        text = (BUNDLE / "SKILL.md").read_text()
        self.assertIn("name: seed-genjutsu", text)
        self.assertLess(len(text.splitlines()), 250)
        alias = ROOT / ".claude/skills/seed-genjutsu"
        self.assertTrue(alias.is_symlink())
        self.assertEqual(alias.resolve(), BUNDLE.resolve())
        for name in RETIRED:
            with self.subTest(name=name):
                self.assertFalse((SKILLS / name).exists())
                self.assertFalse((ROOT / ".claude/skills" / name).is_symlink())

    def test_each_mode_is_loaded_from_a_real_internal_reference(self):
        text = (BUNDLE / "SKILL.md").read_text()
        for mode in MODES:
            with self.subTest(mode=mode):
                self.assertIn(f"references/{mode}.md", text)
                guide = BUNDLE / f"references/{mode}.md"
                self.assertTrue(guide.is_file())
                self.assertGreater(len(guide.read_text()), 300)
                self.assertFalse(guide.read_text().startswith("---"))
        for path in BUNDLE.rglob("*.md"):
            for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", path.read_text()):
                if "://" in target:
                    continue
                with self.subTest(path=path.name, target=target):
                    self.assertTrue((path.parent / target).resolve().exists())

    def test_worked_examples_are_optional_with_original_headings_and_anchors(self):
        for guide, example, heading, _ in EXAMPLES:
            with self.subTest(guide=guide):
                text = (BUNDLE / f"references/{guide}.md").read_text()
                anchor = heading.lower().replace(":", "").replace(",", "").replace(" ", "-")
                self.assertIn(f"[{heading}](#{anchor})", text)
                body = text.split(f"## {heading}\n", 1)[1].strip()
                self.assertEqual(
                    body,
                    f"Optional: read the [full worked example]({example}.md) "
                    "only when a concrete illustration is needed.",
                )
                for entry in ("SKILL.md", "references/restyle.md",
                              "references/motion-recast.md", "references/object-swap.md"):
                    self.assertNotIn(f"{example}.md", (BUNDLE / entry).read_text())

    def test_extracted_worked_examples_preserve_original_blocks_byte_for_byte(self):
        for _, example, heading, digest in EXAMPLES:
            with self.subTest(example=example):
                path = BUNDLE / f"references/{example}.md"
                self.assertTrue(path.is_file(), example)
                content = path.read_bytes()
                self.assertTrue(content.startswith(f"## {heading}\n".encode()))
                self.assertEqual(hashlib.sha256(content).hexdigest(), digest)

    def test_disclosure_inventory_lists_current_references_and_exact_loaded_bytes(self):
        inventory = json.loads(
            (ROOT / "tests/fixtures/prompt_disclosure_inventory.json").read_text()
        )
        item = next(item for item in inventory["skills"] if item["skill"] == "seed-genjutsu")
        self.assertEqual(
            sorted(item["references"]),
            sorted(path.relative_to(ROOT).as_posix()
                   for path in (BUNDLE / "references").glob("*.md")),
        )
        entry = (BUNDLE / "SKILL.md").read_bytes()
        self.assertEqual(item["entry_bytes"], len(entry))
        self.assertEqual(item["after_lines"], len(entry.splitlines()))
        loading = item["representative_path"]
        self.assertEqual(
            loading["loaded_bytes"],
            sum((ROOT / relative).stat().st_size for relative in loading["files"]),
        )
        for _, example, _, _ in EXAMPLES:
            self.assertNotIn(f".agents/skills/seed-genjutsu/references/{example}.md",
                             loading["files"])

    def test_scope_and_preservation_are_not_expanded_by_the_single_entrypoint(self):
        text = " ".join((BUNDLE / "SKILL.md").read_text().lower().split())
        for phrase in (
            "analysis-only", "prompt-only", "do not upload", "do not submit",
            "production state", "manual", "source master", "fractional",
            "audio tails", "approved derivative", "provider rejection",
            "direct", "real people", "no automatic acr", "no sam",
            "review_mode", "approval_mode", "task id",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
        for name in ("seedance-prompt", "template-factory",
                     "seedream-character-sheet", "seedance-virtual-portrait"):
            self.assertTrue((SKILLS / name / "SKILL.md").is_file())

    def test_catalog_and_lock_register_one_local_orchestrator(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        self.assertEqual(catalog["seed-genjutsu"]["kind"], "orchestrator")
        self.assertEqual(lock["seed-genjutsu"]["sourceType"], "local")
        for entries in (catalog, lock):
            self.assertFalse(set(RETIRED) & entries.keys())

    def test_prior_evaluation_modes_and_failure_boundaries_remain_covered(self):
        data = json.loads((BUNDLE / "evals/evals.json").read_text())
        self.assertEqual(data["skill_name"], "seed-genjutsu")
        cases = data["evals"]
        self.assertEqual(len(cases), 41)
        identifiers = [case["id"] for case in cases]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        for mode in ("object-swap", "motion-recast", "restyle", "source-analysis", "execution"):
            self.assertTrue(any(str(value).startswith(f"{mode}-") for value in identifiers))
        for case in cases:
            self.assertTrue(case["prompt"].strip())
            self.assertTrue(case["expected_output"].strip())
            checks = case.get("assertions", case.get("expectations", []))
            self.assertGreaterEqual(len(checks), 2)

    def test_stable_rule_owners_resolve_after_retirement(self):
        rules = json.loads((ROOT / ".agents/contracts/rules.json").read_text())["rules"]
        for rule in rules:
            with self.subTest(rule=rule["id"]):
                self.assertTrue((ROOT / rule["owner_path"]).is_file())
                self.assertFalse(any(f"/{name}/" in rule["owner_path"] for name in RETIRED))

    def test_prompt_modes_allow_provisional_drafts_without_production_side_effects(self):
        for mode in MODES[:4]:
            with self.subTest(mode=mode):
                text = " ".join((BUNDLE / f"references/{mode}.md").read_text().split())
                for term in ("Prompt-only", "provisional", "unresolved",
                             "no uploads", "production locks", "generation"):
                    self.assertIn(term, text)

    def test_execution_uses_internal_guidance_and_preserves_equivalent_cli_fallback(self):
        text = (BUNDLE / "references/execution.md").read_text()
        self.assertNotRegex(text, r"via seed-genjutsu|invoke .?seed-genjutsu")
        self.assertIn("selected internal mode", text)
        self.assertIn("equivalent Ark CLI", text)
        self.assertIn("ambiguous acceptance", text)

    def test_legacy_sound_and_timing_examples_do_not_expand_scope(self):
        swap = (BUNDLE / "references/swap-contract.md").read_text()
        self.assertNotIn("it returns in post", swap)
        self.assertIn("Native audio", swap)
        for name in ("compact-legacy", "integration-and-timing", "legacy-vfx-levels"):
            with self.subTest(reference=name):
                text = " ".join((BUNDLE / f"references/{name}.md").read_text().split())
                for term in ("source sound", "explicit", "scope"):
                    self.assertIn(term, text)
        continuity = " ".join(
            (BUNDLE / "references/fidelity-and-continuity.md").read_text().split()
        )
        for term in ("fractional", "independent", "approved derivative",
                     "complete", "first-frame"):
            self.assertIn(term, continuity)
        self.assertNotIn("ensuring visual continuity", continuity)

    def test_recast_fallback_does_not_require_an_extra_probe_or_intermediate_route(self):
        grammar = (BUNDLE / "references/recast-grammar.md").read_text()
        guards = " ".join(
            (BUNDLE / "references/guards-and-failures.md").read_text().split()
        )
        self.assertNotIn("only if the verification probe", grammar)
        self.assertIn("full-duration native Draft", grammar)
        self.assertIn("optional", grammar)
        self.assertNotIn("then plan B", guards)
        for term in ("approval", "derivative", "full-frame edit", "optional"):
            self.assertIn(term, guards)

    def test_batch_review_and_approval_modes_remain_independent(self):
        text = " ".join(
            (BUNDLE / "references/recast-and-variants.md").read_text().split()
        )
        for term in ("default", "inline", "strict", "review_mode", "approval_mode",
                     "required rules", "explicit user locks"):
            self.assertIn(term, text)
        self.assertNotIn("rows change only by an explicit user decision", text)
        self.assertNotIn("**Prompt review.** Run `prompt-review`", text)

    def test_restyle_callers_accept_direct_people_without_managed_portrait_defaults(self):
        text = (SKILLS / "seedance-effects-studio/references/effects-art-and-style.md").read_text()
        self.assertNotIn("person-free or appropriately asset-bound", text)
        qa = (BUNDLE / "references/restyle-qa.md").read_text()
        self.assertNotIn("match their Virtual", qa)
        self.assertIn("selected", qa)


if __name__ == "__main__":
    unittest.main()
