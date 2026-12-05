import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
CURRENT = {"hyperframes", "hyperframes-cli", "hyperframes-registry"}
RETIRED = {
    f"hyperframes-{suffix}"
    for suffix in ("core", "animation", "keyframes", "creative", "studio", "audio")
}


class HyperframesConsolidationTests(unittest.TestCase):
    def test_only_current_entrypoints_and_aliases_remain(self):
        installed = {path.name for path in SKILLS.glob("hyperframes*") if path.is_dir()}
        self.assertEqual(installed, CURRENT)
        for name in CURRENT:
            alias = ROOT / ".claude/skills" / name
            self.assertTrue(alias.is_symlink())
            self.assertEqual(alias.resolve(), (SKILLS / name).resolve())
        for name in RETIRED:
            self.assertFalse((ROOT / ".claude/skills" / name).is_symlink())
        self.assertFalse((SKILLS / "media-use").exists())

    def test_catalog_and_lock_record_current_sources(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        for name in RETIRED:
            self.assertNotIn(name, catalog)
            self.assertNotIn(name, lock)
        for name in CURRENT:
            self.assertEqual(lock[name]["source"], "heygen-com/hyperframes")
            self.assertEqual(lock[name]["computedHash"], catalog[name]["upstream_hash"])
            self.assertEqual(catalog[name]["source_revision"], "v0.10.15")
            self.assertIn("v0.10.15", catalog[name]["overlay_notes"])

    def test_every_entry_loads_the_runtime_and_policy_overlay(self):
        for name in CURRENT:
            text = (SKILLS / name / "SKILL.md").read_text()
            self.assertIn("references/workspace-overlay.md", text)
            self.assertNotIn("Unless they say no, run", text)
        overlay = (SKILLS / "hyperframes/references/workspace-overlay.md").read_text()
        for expected in (
            "0.8.141", "0.9.80", "Do not change pins", "explicit user scope",
            "HYPERFRAMES_NO_TELEMETRY=1", "not a second production owner",
            "Native generated or supplied audio is sufficient unchanged",
            "no universal hard-cut quota", "non-Latin",
        ):
            self.assertIn(expected, overlay)

    def test_local_audio_helpers_are_complete_without_provider_installation(self):
        root = SKILLS / "hyperframes"
        for relative in (
            "references/mixing.md", "audio/scripts/carve.mjs",
            "audio/scripts/lib/audio-carve.mjs", "audio/scripts/extract-audio-data.py",
            "audio/scripts/trusted_program.py", "scripts/lib/regular-file.mjs",
        ):
            self.assertTrue((root / relative).is_file(), relative)
        for path in root.rglob("*.mjs"):
            for relative in re.findall(r'from\s+["\'](\.[^"\']+)["\']', path.read_text()):
                self.assertTrue((path.parent / relative).is_file(), f"{path}: {relative}")

    def test_active_documents_do_not_link_retired_skill_directories(self):
        documents = [
            ROOT / "README.md",
            * (ROOT / ".agents/contracts").rglob("*.md"),
            * SKILLS.rglob("*.md"),
        ]
        for document in documents:
            for target in re.findall(r"\]\(([^)]+)\)", document.read_text()):
                if "://" not in target:
                    self.assertFalse(any(f"{name}/" in target for name in RETIRED), target)


if __name__ == "__main__":
    unittest.main()
