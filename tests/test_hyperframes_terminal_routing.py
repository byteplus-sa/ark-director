from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HF = ROOT / ".agents/skills/hyperframes"


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def prose(relative: str) -> str:
    return " ".join(read(relative).split()).lower()


class TerminalRoutingTests(unittest.TestCase):
    def test_consolidated_entry_does_not_self_dispatch_as_a_missing_workflow(self):
        text = prose(".agents/skills/hyperframes/references/workspace-overlay.md")
        for phrase in (
            "never self-dispatch back to this entry",
            "if no installed capability fits",
            "report the gap",
            "do not reconstruct an absent workflow",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_registered_production_retains_one_owner(self):
        text = prose(".agents/skills/hyperframes/references/workspace-overlay.md")
        for phrase in (
            "not a second production owner",
            "canonical brief",
            "review and approval modes",
            "studio stage gates",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_companion_continuity_does_not_revive_a_missing_workflow(self):
        text = prose(".agents/skills/hyperframes/references/workspace-overlay.md")
        self.assertIn("recorded", text)
        self.assertIn("continuity", text)
        self.assertIn("do not start another intake", text)
        self.assertIn("missing workflow owner", text)

    def test_consolidated_references_are_available_without_extra_skills(self):
        for name in ("format", "motion", "runtimes", "look", "sound", "mixing"):
            path = HF / "references" / f"{name}.md"
            with self.subTest(reference=name):
                self.assertTrue(path.is_file())
                self.assertIn("workspace-overlay.md", path.read_text())
        text = prose(".agents/skills/hyperframes/references/workspace-overlay.md")
        self.assertIn("not implicit installations", text)

    def test_removed_names_are_absent_from_hyperframes_runtime_docs(self):
        for path in HF.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".yaml", ".json", ".py"}:
                with self.subTest(file=path.relative_to(ROOT)):
                    text = path.read_text(encoding="utf-8")
                    self.assertNotIn("general-video", text)
                    self.assertNotIn("woodblock-poster", text)

    def test_readme_records_the_untracked_local_trae_alias(self):
        readme = prose("README.md")
        self.assertIn(".trae/skills/general-video", readme)
        self.assertIn("not tracked", readme)
        import subprocess

        tracked = subprocess.run(
            ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout.splitlines()
        self.assertFalse(any(path.startswith(".trae/") for path in tracked))


if __name__ == "__main__":
    unittest.main()
