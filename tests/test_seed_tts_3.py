import hashlib
import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "seed-tts-3"
BUNDLE = ROOT / ".agents/skills" / NAME
EXPECTED_FILES = {
    "SKILL.md",
    "references/tags.md",
    "references/languages.md",
    "references/expressive-speech.md",
    "references/multilingual-dialogue.md",
}
LANGUAGE_DEFAULT = re.compile(
    r"(?i)\b(?:default|always|assume|fallback)\b[^\n.]*"
    r"\b(?:Tagalog|Taglish|Filipino)\b|"
    r"\b(?:Tagalog|Taglish|Filipino)\b[^\n.]*"
    r"\b(?:default|always|assume|fallback)\b"
)


def speech_sentences(text: str) -> list[str]:
    sentences = []
    start = 0
    for match in re.finditer(r"[.!?。！？]", text):
        position = match.start()
        is_decimal_point = (
            match.group() == "."
            and 0 < position < len(text) - 1
            and text[position - 1].isdecimal()
            and text[position + 1].isdecimal()
        )
        if is_decimal_point:
            continue
        sentence = text[start : match.end()].strip()
        if sentence:
            sentences.append(sentence)
        start = match.end()
    remainder = text[start:].strip()
    if remainder:
        sentences.append(remainder)
    return sentences


class SeedTts3Tests(unittest.TestCase):
    def test_one_complete_prompt_only_bundle_is_installed(self):
        actual = {
            path.relative_to(BUNDLE).as_posix()
            for path in BUNDLE.rglob("*")
            if path.is_file()
        }
        self.assertEqual(actual, EXPECTED_FILES)
        self.assertFalse((ROOT / ".agents/skills/seed-tts-3-prompting").exists())

    def test_metadata_and_usage_keep_generation_outside_the_skill(self):
        text = (BUNDLE / "SKILL.md").read_text()
        self.assertRegex(text, rf"(?m)^name: {NAME}$")
        self.assertIn("speech prompts", text)
        self.assertIn("Do not make API calls", text)
        self.assertIn("Do not load or require another skill", text)
        self.assertLessEqual(len(text.splitlines()), 500)
        for document in BUNDLE.rglob("*.md"):
            self.assertNotRegex(
                document.read_text(),
                r"```(?:json|python|bash)|language_code|speaker_id|"
                r"model_id|pause_ms|BEATS_|PPE_ENV",
            )

    def test_reference_links_are_portable_and_private_urls_are_excluded(self):
        for document in BUNDLE.rglob("*.md"):
            text = document.read_text()
            with self.subTest(document=document.name):
                self.assertNotRegex(
                    text,
                    r"(?:larkoffice|larksuite|feishu)\.(?:com|cn)|/(?:Users|home)/",
                )
                for target in re.findall(r"\]\(([^)]+)\)", text):
                    if "://" in target or target.startswith("#"):
                        continue
                    destination = (document.parent / target.split("#")[0]).resolve()
                    self.assertTrue(destination.is_relative_to(BUNDLE.resolve()))
                    self.assertTrue(destination.is_file(), target)

    def test_tag_catalogue_preserves_exact_counts_and_unverified_controls(self):
        text = (BUNDLE / "references/tags.md").read_text()
        tags = re.findall(r"^- `(\[[^\]]+\])`$", text, re.MULTILINE)
        self.assertEqual(len(tags), 82)
        self.assertEqual(len(set(tags)), 82)
        for heading, count in (
            ("Emotion", 31),
            ("Paralanguage", 28),
            ("Voice Attribute", 23),
        ):
            section = text.split(f"## {heading} ({count})\n", 1)[1].split("\n## ", 1)[0]
            self.assertEqual(len(re.findall(r"^- `", section, re.MULTILINE)), count)
        self.assertNotIn("[choked up]", tags)
        self.assertIn("support is unverified", text)
        self.assertIn("supplied", text)

    def test_language_catalogue_preserves_coverage_without_accent_guarantees(self):
        text = (BUNDLE / "references/languages.md").read_text()
        rows = re.findall(r"^\| ([^|]+) \| `([^`]+)` \| (P\d) \|$", text, re.MULTILINE)
        self.assertEqual(len(rows), 101)
        self.assertEqual(len({code for _, code, _ in rows}), 101)
        self.assertEqual(
            Counter(group for _, _, group in rows),
            {"P0": 15, "P1": 7, "P2": 32, "P3": 47},
        )
        self.assertIn("not interface", text)
        self.assertIn("coverage is undocumented", text)
        self.assertIn("Taglish is requested", text)

    def test_every_spoken_example_has_documented_sentence_level_controls(self):
        allowed = set(
            re.findall(
                r"^- `(\[[^\]]+\])`$",
                (BUNDLE / "references/tags.md").read_text(),
                re.MULTILINE,
            )
        )
        for document in BUNDLE.rglob("*.md"):
            for speech in re.findall(
                r"```text\n(.*?)\n```", document.read_text(), re.DOTALL
            ):
                with self.subTest(document=document.name, speech=speech[:40]):
                    self.assertTrue(re.sub(r"\[[^\]]+\]", "", speech).strip())
                    self.assertLessEqual(
                        set(re.findall(r"\[[^\]]+\]", speech)), allowed
                    )
                    self.assertNotRegex(
                        speech, r"Speaker [AB]:|\[speaker|\[pause|\[reset"
                    )
                    for sentence in speech_sentences(speech):
                        self.assertRegex(sentence, r"^(?:\[[^\]]+\])+\S")

    def test_sentence_checker_preserves_decimals_and_real_boundaries(self):
        for text, expected in (
            ("Pay 3.14 dollars. Then pay 5.", ["Pay 3.14 dollars.", "Then pay 5."]),
            ("Version 2.5. Next.", ["Version 2.5.", "Next."]),
            ("Pay 5. Next.", ["Pay 5.", "Next."]),
            ("こんにちは。안녕하세요!", ["こんにちは。", "안녕하세요!"]),
            (" \n ", []),
            ("No final punctuation", ["No final punctuation"]),
        ):
            with self.subTest(text=text):
                self.assertEqual(speech_sentences(text), expected)

    def test_exact_text_empty_input_and_listening_limits_remain_explicit(self):
        text = " ".join((BUNDLE / "SKILL.md").read_text().split())
        for concept in (
            "tags-only revision changes only",
            "text is empty",
            "required dialogue turn is missing",
            "without approval",
            "NASA",
            "Japanese and Korean",
            "contradictory",
            "not an audio test",
            "listening review",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)

    def test_literal_brackets_require_clarification_not_invented_escaping(self):
        text = " ".join((BUNDLE / "SKILL.md").read_text().split())
        for concept in (
            "literal bracketed speech",
            "not permission to remove it",
            "literal escape syntax is unverified",
            "ask for approval",
            "Do not invent escaping",
            "unresolved literal-versus-control conflict",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)
        self.assertIn("The label says `[happy]`.", text)

    def test_language_default_guard_catches_either_word_order(self):
        for statement in (
            "Default to Taglish.",
            "Use Tagalog by default.",
            "Filipino is the fallback language.",
            "Always use Tagalog.",
        ):
            with self.subTest(statement=statement):
                self.assertIsNotNone(LANGUAGE_DEFAULT.search(statement))
        for statement in (
            "Use the requested language.",
            "Pure Tagalog stays in Tagalog.",
            "Taglish only when requested.",
        ):
            with self.subTest(statement=statement):
                self.assertIsNone(LANGUAGE_DEFAULT.search(statement))

    def test_claude_alias_resolves_to_the_same_project_bundle(self):
        alias = ROOT / ".claude/skills" / NAME
        self.assertTrue(alias.is_symlink())
        self.assertEqual(alias.readlink().as_posix(), f"../../.agents/skills/{NAME}")
        self.assertEqual(alias.resolve(), BUNDLE.resolve())

    def test_language_examples_remain_opt_in_not_market_defaults(self):
        text = " ".join((BUNDLE / "SKILL.md").read_text().split())
        self.assertIn("Write each segment in its intended language", text)
        self.assertIn("Do not translate unless requested", text)
        self.assertIn("user's requested language", text)
        languages = (BUNDLE / "references/languages.md").read_text()
        self.assertIn("only when Taglish is requested", languages)
        expressive = (BUNDLE / "references/expressive-speech.md").read_text()
        self.assertIn("For pure Tagalog, keep the speech in Tagalog", expressive)
        self.assertIn("For Taglish, preserve intentional", expressive)
        for document in BUNDLE.rglob("*.md"):
            with self.subTest(document=document.name):
                self.assertNotRegex(document.read_text(), LANGUAGE_DEFAULT)

    def test_routing_preserves_existing_audio_defaults_and_manual_maintenance(self):
        agents = " ".join((ROOT / "AGENTS.md").read_text().split())
        self.assertIn(f"`{NAME}` only for explicitly selected Seed TTS 3", agents)
        self.assertIn("existing audio skills and defaults unchanged", agents)
        self.assertIn("outside automated sync allowlists", agents)
        readme = (ROOT / "README.md").read_text()
        self.assertEqual(len(re.findall(rf"(?m)^\| \*\*{NAME}\*\* \|", readme)), 1)
        self.assertIn("| **seed-audio-prompt** |", readme)
        sync = ROOT / ".agents/skills/sync-skills/scripts/sync.sh"
        if sync.exists():
            allowlist = re.search(
                r'^ALLOWLIST="([^"]+)"', sync.read_text(), re.MULTILINE
            )
            self.assertNotIn(NAME, allowlist.group(1).split())

    def test_production_catalogues_record_source_provenance_and_reviewed_hashes(self):
        catalog_path = ROOT / ".agents/catalog/skills.json"
        if not catalog_path.exists():
            self.skipTest("Prompt-only workspace has no production catalogue")
        catalog = json.loads(catalog_path.read_text())["skills"][NAME]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"][NAME]
        inventory = json.loads((ROOT / ".agents/catalog/integrity.json").read_text())[
            "files"
        ]
        self.assertEqual(catalog["kind"], "leaf")
        self.assertEqual(catalog["dependencies"], [])
        self.assertIn("user-supplied", lock["sourceNotes"])
        self.assertIn("internal", lock["sourceNotes"])
        self.assertEqual(lock["skillPath"], f".agents/skills/{NAME}/SKILL.md")
        self.assertEqual(
            lock["computedHash"],
            hashlib.sha256((BUNDLE / "SKILL.md").read_bytes()).hexdigest(),
        )
        for relative in EXPECTED_FILES:
            path = BUNDLE / relative
            self.assertEqual(
                inventory[path.relative_to(ROOT).as_posix()],
                hashlib.sha256(path.read_bytes()).hexdigest(),
            )


if __name__ == "__main__":
    unittest.main()
