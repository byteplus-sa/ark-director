"""The HyperFrames generic fallback must be terminal, not a self-dispatch loop.

The removed `general-video` companion/freeform executor is no longer vendored.
Row 10 of the § 2 route table must not route fresh creation back to the
`/hyperframes` entry as if it were a workflow owner; it either names an exact-fit
installed domain skill or stops and asks the owner to vendor one.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HF = ROOT / ".agents/skills/hyperframes"


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def prose(relative: str) -> str:
    return " ".join(read(relative).split()).lower()


def route_rows(skill_md: str) -> list[tuple[str, str]]:
    rows = []
    for line in skill_md.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 3 and re.match(r"^\d+$", cells[0]):
            rows.append((cells[1], cells[2]))
    return rows


class TerminalRoutingTests(unittest.TestCase):
    def test_row_10_does_not_self_dispatch_to_the_entry(self):
        rows = route_rows(read(".agents/skills/hyperframes/SKILL.md"))
        fallback = next(
            cell for request, cell in rows if "any other custom" in request.lower()
        )
        self.assertNotIn("`/hyperframes`", fallback)
        for phrase in (
            "no vendored workflow owner",
            "exact fit",
            "never re-enter this entry as a workflow",
            "do not invent a freeform renderer",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, fallback.lower())

    def test_route_paragraph_marks_row_10_as_no_owner(self):
        text = prose(".agents/skills/hyperframes/SKILL.md")
        for phrase in (
            "row 10 names no workflow owner",
            "this entry is never routed to as one",
            "its own `skill.md` is not a workflow contract",
            "without one the request is terminal here",
            "do not reconstruct a freeform or companion renderer from memory",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_companion_continuity_does_not_revive_a_missing_workflow(self):
        expectations = {
            ".agents/skills/hyperframes/SKILL.md": "revived missing workflow",
            ".agents/skills/hyperframes/references/brief-contract.md": "missing workflow owner",
        }
        for relative, phrase in expectations.items():
            with self.subTest(file=relative):
                text = prose(relative)
                self.assertIn("recorded", text)
                self.assertIn("continuity", text)
                self.assertIn(phrase, text)

    def test_references_describe_installed_domains_not_a_companion_pipeline(self):
        expectations = {
            ".agents/skills/hyperframes/references/brief-contract.md": "installed domain skills",
            ".agents/skills/hyperframes/references/brief-format.md": "installed domain skills",
            ".agents/skills/hyperframes/references/intent-interview.md": "installed domain skills",
            ".agents/skills/hyperframes/references/capability-menu.md": "installed-domain",
            ".agents/skills/hyperframes/references/production-loop.md": "installed tools",
        }
        for relative, phrase in expectations.items():
            with self.subTest(file=relative):
                text = prose(relative)
                self.assertIn(phrase, text)
                self.assertNotIn("freeform build", text)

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
