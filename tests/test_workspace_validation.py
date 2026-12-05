import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "workspace_validation", ROOT / ".agents/scripts/validate_workspace.py"
)
validation = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = validation
SPEC.loader.exec_module(validation)


class WorkspaceValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / ".agents/skills/example/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text(
            "---\nname: example\ndescription: A useful example.\n---\n# Example\n"
        )

    def test_valid_metadata_and_name(self):
        self.assertEqual(validation.validate_skill(self.skill)[1], [])

    def test_reviewed_integrity_matches_published_skill_files(self):
        inventory = os.environ.get("WORKSPACE_TEST_INVENTORY")
        portable_files = validation.read_inventory(ROOT, Path(inventory) if inventory else None)
        current = {
            relative: digest
            for relative, digest in validation.bundle_hashes(ROOT, portable_files).items()
            if relative in portable_files
        }
        recorded = json.loads(
            (ROOT / ".agents/catalog/integrity.json").read_text()
        )["files"]
        mismatches = sorted(
            relative
            for relative in set(recorded) | set(current)
            if recorded.get(relative) != current.get(relative)
        )
        self.assertEqual(mismatches, [])

    def test_local_only_skill_does_not_enter_published_catalog_or_integrity(self):
        portable = {".agents/skills/example/SKILL.md", "README.md", "AGENTS.md"}
        private = self.root / ".agents/skills/local-only/SKILL.md"
        private.parent.mkdir()
        private.write_text("Private notes with [an unpublished file](missing.md).")
        private_eval = self.skill.parent / "evals/evals.json"
        private_eval.parent.mkdir()
        private_eval.write_text("unpublished draft")
        catalog = self.root / ".agents/catalog"
        catalog.mkdir()
        (catalog / "skills.json").write_text(json.dumps({"skills": {
            "example": {"description": "A useful example.", "kind": "leaf"}
        }}))
        (self.root / "skills-lock.json").write_text(json.dumps({"skills": {"example": {}}}))
        (self.root / "README.md").write_text("| **example** | A useful example. |")
        (self.root / "AGENTS.md").write_text("# Workspace")
        (self.root / ".agents/contracts").mkdir()
        (self.root / ".agents/contracts/rules.json").write_text('{"rules":[]}')
        digest = hashlib.sha256(self.skill.read_bytes()).hexdigest()
        (catalog / "integrity.json").write_text(json.dumps({"files": {
            ".agents/skills/example/SKILL.md": digest
        }}))
        stats, errors = validation.validate_workspace(self.root, portable)
        self.assertEqual(errors, [])
        self.assertEqual(stats["skills"], 1)
        self.assertEqual(stats["local_only_skills"], 1)
        promoted = portable | {".agents/skills/local-only/SKILL.md"}
        self.assertIn("catalog.coverage", {f.rule_id for f in validation.validate_workspace(self.root, promoted)[1]})
        self.skill.unlink()
        self.assertIn("bundle.integrity", {f.rule_id for f in validation.validate_workspace(self.root, portable)[1]})

    def test_catalog_sync_accepts_prospective_archive_inventory_without_git(self):
        catalog = self.root / ".agents/catalog"
        catalog.mkdir()
        (catalog / "skills.json").write_text(json.dumps({"skills": {"example": {
            "kind": "leaf", "description": "Old", "readme_summary": "A useful example."
        }}}))
        (self.root / "skills-lock.json").write_text(json.dumps({"skills": {"example": {"sourceType": "local"}}}))
        (self.root / "README.md").write_text("| **example** | Old. |")
        candidate = self.skill.parent / "references/next.md"
        candidate.parent.mkdir()
        candidate.write_text("Prospective reference.")
        (candidate.parent / "private.md").write_text("Unpublished notes.")
        expected = [path.relative_to(self.root).as_posix() for path in (self.skill, candidate)]
        inventory = self.root / "inventory.json"
        inventory.write_text(json.dumps(expected))
        cli = [sys.executable, str(ROOT / ".agents/scripts/sync_catalog.py"), "--root", str(self.root), "--refresh-integrity"]

        unavailable = subprocess.run(cli, text=True, capture_output=True, check=False)
        self.assertEqual(unavailable.returncode, 1)
        self.assertIn("--inventory", json.loads(unavailable.stdout)["error"])
        self.assertFalse((catalog / "integrity.json").exists())

        preview = subprocess.run([*cli, "--inventory", str(inventory)], text=True, capture_output=True, check=False)
        self.assertEqual(preview.returncode, 1)
        self.assertIn(str((catalog / "integrity.json").resolve()), json.loads(preview.stdout)["changed"])
        self.assertFalse((catalog / "integrity.json").exists())

        subprocess.run([*cli, "--inventory", str(inventory), "--write"], check=True, capture_output=True)
        self.assertEqual(set(json.loads((catalog / "integrity.json").read_text())["files"]), set(expected))
        clean = subprocess.run([*cli, "--inventory", str(inventory)], check=True, capture_output=True)
        self.assertEqual(json.loads(clean.stdout)["changed"], [])

    def test_invalid_yaml_and_name_return_diagnostics(self):
        self.skill.write_text("---\nname: example\ndescription: invalid: value\n---\n")
        self.assertTrue(validation.validate_skill(self.skill)[1])
        self.skill.write_text("---\nname: different\ndescription: Example\n---\n")
        self.assertTrue(validation.validate_skill(self.skill)[1])

    def test_missing_and_untracked_runtime_reference_fail(self):
        doc = self.root / "AGENTS.md"
        doc.write_text("[Contract](.agents/contracts/policy.md)\n")
        findings = validation.validate_links(self.root, [doc], {"AGENTS.md"})
        self.assertTrue(findings)
        target = self.root / ".agents/contracts/policy.md"
        target.parent.mkdir(parents=True)
        target.write_text("# Policy\n")
        self.assertTrue(validation.validate_links(self.root, [doc], {"AGENTS.md"}))
        self.assertEqual(
            validation.validate_links(
                self.root, [doc], {"AGENTS.md", ".agents/contracts/policy.md"}
            ),
            [],
        )

    def test_example_code_links_are_not_runtime_dependencies(self):
        doc = self.root / "AGENTS.md"
        doc.write_text(
            "```markdown\n[Example](image_1)\n```\n[Web](https://example.com)\n"
        )
        self.assertEqual(validation.validate_links(self.root, [doc], {"AGENTS.md"}), [])

    def test_legacy_evaluation_expectations_load_without_rewriting(self):
        path = self.root / "evals.json"
        body = {
            "skill_name": "example",
            "evals": [{"id": 1, "prompt": "Do it", "expectations": ["Useful result"]}],
        }
        path.write_text(json.dumps(body))
        cases = validation.load_evaluations(path)
        self.assertEqual(cases[0]["assertions"], ["Useful result"])
        self.assertEqual(json.loads(path.read_text()), body)

    def test_invalid_eval_case_fails(self):
        path = self.root / "evals.json"
        path.write_text('{"evals": [{"id": 1, "prompt": ""}]}')
        with self.assertRaises(ValueError):
            validation.load_evaluations(path)


if __name__ == "__main__":
    unittest.main()
