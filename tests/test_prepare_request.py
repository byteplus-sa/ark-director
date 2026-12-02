from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/scripts"))
SPEC = importlib.util.spec_from_file_location(
    "prepare_request", ROOT / ".agents/scripts/prepare_request.py"
)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)
validation = sys.modules["validate_request"]

CAPABILITIES = {
    "model": "dreamina-seedance-2-5-260628",
    "source": "fixture tool schema",
    "verified_at": "2026-09-24T00:00:00Z",
    "operations": ["generate"],
    "parameters": {
        "resolution": {"enum": ["480p"]},
        "draft": {"type": "boolean"},
        "ratio": {"enum": ["9:16"]},
        "duration": {"type": "integer", "minimum": 4, "maximum": 30},
        "generate_audio": {"type": "boolean"},
    },
    "required_parameters": ["resolution", "ratio", "duration"],
    "reference_roles": ["reference_image", "reference_video"],
    "max_references": 5,
    "supports_first_frame_with_reference_images": False,
}


def sha(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


class PrepareRequestTests(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory(prefix="prepare-request-test-")
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name) / "demo"
        element = self.root / "elements/hero"
        element.mkdir(parents=True)
        (self.root / "project.md").write_text(
            "# Demo\n\nLegacy brief without an explicit approval mode.\n"
        )
        (element / "char_hero_v01.png").write_bytes(b"hero image")
        (element / "vid_hero_motion_v01.mp4").write_bytes(b"hero video")
        (element / "prop_hero_v01.png").write_bytes(b"prop image")
        (element / "character.md").write_text(
            "---\nselected_variant: char_hero_v01.png\n---\n"
        )
        (element / "motion.md").write_text(
            "---\nselected_variant: vid_hero_motion_v01.mp4\n---\n"
        )
        (element / "prop.md").write_text(
            "---\nselected_variant: prop_hero_v01.png\n---\n"
        )
        shot = self.root / "scenes/scene-01/s01_sh010"
        shot.mkdir(parents=True)
        self.prompt = "scenes/scene-01/s01_sh010/prompt_s01_sh010_t01_v01.md"
        (self.root / self.prompt).write_text(
            "@Image 1 walks as in @Video 1 and lifts @Image 2.\n"
        )
        (self.root / "capabilities").mkdir()
        (self.root / "capabilities/seedance-2-5.json").write_text(
            json.dumps(CAPABILITIES)
        )

    def argv(self, *extra: str) -> list[str]:
        return [
            "--project",
            str(self.root),
            "--asset",
            "s01_sh010_t01_v01",
            "--prompt",
            self.prompt,
            "--model",
            "dreamina-seedance-2-5-260628",
            "--operation",
            "generate",
            "--param",
            "resolution=480p",
            "--param",
            "draft=true",
            "--param",
            "ratio=9:16",
            "--param",
            "duration=8",
            "--param",
            "generate_audio=true",
            "--ref",
            "elements/hero/char_hero_v01.png:reference_image:elements/hero/character.md",
            "--ref",
            "elements/hero/vid_hero_motion_v01.mp4:reference_video:elements/hero/motion.md",
            "--ref",
            "elements/hero/prop_hero_v01.png:reference_image:elements/hero/prop.md:selected_variant",
            "--expected-output",
            "scenes/scene-01/s01_sh010/vid_s01_sh010_t01_v01.mp4",
            *extra,
        ]

    def run_cli(self, argv: list[str]) -> tuple[int, dict[str, Any]]:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = MODULE.main(argv)
        return code, json.loads(output.getvalue())

    def test_write_only_empty_review_path_preserves_project_files(self) -> None:
        for existing in (False, True):
            with self.subTest(existing=existing):
                if existing:
                    code, result = self.run_cli(self.argv("--write"))
                    self.assertEqual(code, 0, result)
                    (self.root / self.prompt).write_text(
                        "@Image 1 pauses beside @Video 1 and @Image 2.\n"
                    )
                before = {
                    path.relative_to(self.root): path.read_bytes()
                    for path in self.root.rglob("*") if path.is_file()
                }
                extra = ["--replace-unregistered"] if existing else []
                code, result = self.run_cli(
                    self.argv("--write", "--review", "", *extra)
                )
                self.assertEqual(code, 1, result)
                self.assertIn("input.readable", str(result))
                self.assertEqual(
                    {
                        path.relative_to(self.root): path.read_bytes()
                        for path in self.root.rglob("*") if path.is_file()
                    },
                    before,
                )

    def write_review(self, request_hash: str) -> None:
        (self.root / "reviews").mkdir(exist_ok=True)
        (self.root / "reviews/review_s01_sh010_t01_v01.json").write_text(
            json.dumps(
                {
                    "schema_version": 1,
                    "request_sha256": request_hash,
                    "reviewer_status": "complete",
                    "checks": [
                        {
                            "rule_id": "references.ordered_bindings",
                            "status": "pass",
                            "evidence": "Bindings match inputs",
                        }
                    ],
                }
            )
        )

    def test_dry_run_builds_valid_request_and_writes_nothing(self) -> None:
        code, result = self.run_cli(self.argv())
        self.assertEqual(code, 0, result)
        request = result["request"]
        self.assertEqual(
            validation.schema_findings(request, "generation-request.schema.json"), []
        )
        self.assertEqual(
            request["operation_id"],
            "seedance25-s01-sh010-t01-v01-" + datetime.now(UTC).strftime("%Y%m%d"),
        )
        self.assertEqual(request["submission_status"], "prepared")
        self.assertIsNone(request["provider_task_id"])
        self.assertEqual(
            request["extensions"]["expected_output"],
            "scenes/scene-01/s01_sh010/vid_s01_sh010_t01_v01.mp4",
        )
        self.assertFalse((self.root / "requests").exists())
        self.assertFalse((self.root / "task_ids.json").exists())

    def register_draft(self, **changes: Any) -> None:
        _, result = self.run_cli(self.argv())
        draft = result["request"]
        draft.update(
            params={"draft": True, "resolution": "480p", "duration": 8},
            submission_status="terminal",
            provider_task_id="cgt-draft-1",
            provider_status="succeeded",
            review_status="approved",
        )
        draft.update(changes)
        (self.root / "task_ids.json").write_text(
            json.dumps({"schema_version": 1, "tasks": [draft]})
        )

    def promotion_argv(self, task_id: str = "cgt-draft-1") -> list[str]:
        return [
            "--project",
            str(self.root),
            "--asset",
            "s01_sh010_final_v01",
            "--prompt",
            self.prompt,
            "--model",
            "dreamina-seedance-2-5-260628",
            "--operation",
            "generate",
            "--param",
            f"draft_task_id={task_id}",
            "--param",
            "resolution=1080p",
            "--expected-output",
            "scenes/scene-01/s01_sh010/s01_sh010_final_v01.mp4",
        ]

    def promotion_rules(self, result: dict[str, Any]) -> set[str]:
        return {finding["rule_id"] for finding in result["findings"]}

    def test_draft_promotion_without_references_is_a_valid_request(self) -> None:
        self.register_draft()
        code, result = self.run_cli(self.promotion_argv())
        self.assertEqual(code, 0, result)
        self.assertEqual(result["findings"], [])
        self.assertEqual(result["request"]["references"], [])
        self.assertEqual(result["request"]["params"]["draft_task_id"], "cgt-draft-1")

    def test_draft_promotion_of_unregistered_id_is_refused(self) -> None:
        self.register_draft()
        code, result = self.run_cli(self.promotion_argv("cgt-draft-typo"))
        self.assertEqual(code, 1, result)
        self.assertIn("seedance.draft_promotion_source", self.promotion_rules(result))
        self.assertIn("references.ordered_bindings", self.promotion_rules(result))

    def test_draft_promotion_of_unreviewed_draft_is_refused(self) -> None:
        self.register_draft(review_status="review")
        code, result = self.run_cli(self.promotion_argv())
        self.assertEqual(code, 1, result)
        self.assertIn("seedance.draft_promotion_source", self.promotion_rules(result))

    def test_explicit_curl_transport_is_recorded_in_request(self) -> None:
        code, result = self.run_cli(self.argv("--transport", "curl"))
        self.assertEqual(code, 0, result)
        request = result["request"]
        self.assertEqual(request["transport"], "curl")
        self.assertEqual(
            validation.schema_findings(
                {"schema_version": 1, "tasks": [request]},
                "task-registry.schema.json",
            ),
            [],
        )

    def test_hash_is_deterministic_and_matches_validator(self) -> None:
        _, first = self.run_cli(self.argv())
        _, second = self.run_cli(self.argv())
        self.assertEqual(first["request_sha256"], second["request_sha256"])
        request = first["request"]
        expected = validation.compute_request_hash(
            (self.root / self.prompt).read_bytes(),
            request["references"],
            request["model"],
            request["operation"],
            request["params"],
        )
        self.assertEqual(request["request_sha256"], expected)
        self.assertEqual(first["request_sha256"], expected)

    def test_bindings_follow_order_and_media_kind(self) -> None:
        _, result = self.run_cli(self.argv())
        references = result["request"]["references"]
        self.assertEqual(
            [ref["binding"] for ref in references],
            ["@Image 1", "@Video 1", "@Image 2"],
        )
        self.assertEqual(references[0]["sha256"], sha(b"hero image"))
        self.assertEqual(
            references[1]["approval_evidence"],
            {"manifest": "elements/hero/motion.md", "field": "selected_variant"},
        )

    def test_param_typing(self) -> None:
        params = MODULE.parse_params(
            [
                "ratio=9:16",
                "duration=8",
                "audio=true",
                "res=720p",
                'label="8"',
                "x=null",
            ]
        )
        self.assertEqual(
            params,
            {
                "ratio": "9:16",
                "duration": 8,
                "audio": True,
                "res": "720p",
                "label": "8",
                "x": None,
            },
        )
        self.assertEqual(MODULE.parse_params(["v=NaN"]), {"v": "NaN"})
        with self.assertRaises(ValueError):
            MODULE.parse_params(["a=1", "a=2"])

    def test_rejects_traversal_and_absolute_paths(self) -> None:
        outside = Path(self.directory.name) / "outside.png"
        outside.write_bytes(b"outside")
        for ref in (
            "../outside.png:reference_image:elements/hero/character.md",
            f"{outside}:reference_image:elements/hero/character.md",
        ):
            argv = self.argv()
            argv[argv.index("--ref") + 1] = ref
            code, result = self.run_cli(argv + ["--write"])
            self.assertEqual(code, 1)
            self.assertFalse(result["ok"])
        argv = self.argv()
        argv[argv.index("--prompt") + 1] = "../prompt.md"
        code, _ = self.run_cli(argv)
        self.assertEqual(code, 1)
        self.assertFalse((self.root / "requests").exists())

    def test_unselected_reference_blocks_write(self) -> None:
        (self.root / "elements/hero/prop.md").write_text(
            "---\nselected_variant: auto\n---\n"
        )
        code, result = self.run_cli(self.argv("--write"))
        self.assertEqual(code, 1)
        self.assertIn(
            "approval.explicit_choice", [f["rule_id"] for f in result["findings"]]
        )
        self.assertFalse((self.root / "requests").exists())

    def test_write_refuses_to_overwrite_different_request(self) -> None:
        code, result = self.run_cli(self.argv("--write"))
        self.assertEqual(code, 0, result)
        path = self.root / "requests/request_s01_sh010_t01_v01.json"
        self.assertEqual(result["path"], "requests/request_s01_sh010_t01_v01.json")
        written = json.loads(path.read_text())
        self.assertEqual(written["request_sha256"], result["request_sha256"])
        code, _ = self.run_cli(self.argv("--write"))
        self.assertEqual(code, 0)
        original = path.read_bytes()
        argv = self.argv("--write")
        argv[argv.index("duration=8")] = "duration=10"
        code, result = self.run_cli(argv)
        self.assertEqual(code, 1)
        self.assertIn("overwrite", result["findings"][0]["message"])
        self.assertEqual(path.read_bytes(), original)

    def test_register_appends_once(self) -> None:
        _, dry = self.run_cli(self.argv())
        self.write_review(dry["request_sha256"])
        register = (
            "--write",
            "--register",
            "--review",
            "reviews/review_s01_sh010_t01_v01.json",
            "--capabilities",
            "capabilities/seedance-2-5.json",
            "--required-rule",
            "references.ordered_bindings",
        )
        code, result = self.run_cli(self.argv(*register))
        self.assertEqual(code, 0, result)
        self.assertEqual(result["registered"], dry["request"]["operation_id"])
        tasks = json.loads((self.root / "task_ids.json").read_text())["tasks"]
        self.assertEqual(tasks, [dry["request"]])
        code, result = self.run_cli(self.argv(*register))
        self.assertEqual(code, 1)
        self.assertEqual(result["findings"][0]["rule_id"], "registry.prepare")
        tasks = json.loads((self.root / "task_ids.json").read_text())["tasks"]
        self.assertEqual(len(tasks), 1)

    def test_registration_uses_one_preflight_and_rechecks_changed_reference(self) -> None:
        _, dry = self.run_cli(self.argv())
        self.write_review(dry["request_sha256"])
        previous = MODULE.register_operation
        reference = self.root / "elements/hero/vid_hero_motion_v01.mp4"

        def change_before_registration(*args: Any, **kwargs: Any) -> None:
            reference.write_bytes(b"changed after preflight")
            previous(*args, **kwargs)

        with (
            patch.object(MODULE, "validate_request", wraps=MODULE.validate_request) as preflight,
            patch.object(MODULE, "register_operation", side_effect=change_before_registration),
        ):
            code, result = self.run_cli(self.register_args())
        self.assertEqual(preflight.call_count, 1)
        self.assertEqual(code, 1)
        self.assertIn("reference content changed", result["findings"][0]["message"].lower())
        if (self.root / "task_ids.json").exists():
            self.assertEqual(json.loads((self.root / "task_ids.json").read_text())["tasks"], [])

    def register_args(self, *extra: str) -> list[str]:
        return self.argv(
            "--write",
            "--register",
            "--review",
            "reviews/review_s01_sh010_t01_v01.json",
            "--capabilities",
            "capabilities/seedance-2-5.json",
            "--required-rule",
            "references.ordered_bindings",
            *extra,
        )

    def test_edited_prompt_cannot_overwrite_a_request_without_the_flag(self) -> None:
        code, _ = self.run_cli(self.argv("--write"))
        self.assertEqual(code, 0)
        (self.root / self.prompt).write_text(
            "@Image 1 walks as in @Video 1 and carefully lifts @Image 2.\n"
        )
        code, result = self.run_cli(self.argv("--write"))
        self.assertEqual(code, 1)
        self.assertIn("Refusing to overwrite", json.dumps(result))

    def test_replace_unregistered_rewrites_a_never_registered_request(self) -> None:
        _, first = self.run_cli(self.argv("--write"))
        (self.root / self.prompt).write_text(
            "@Image 1 walks as in @Video 1 and carefully lifts @Image 2.\n"
        )
        code, result = self.run_cli(self.argv("--write", "--replace-unregistered"))
        self.assertEqual(code, 0, result)
        self.assertNotEqual(result["request_sha256"], first["request_sha256"])
        written = json.loads(
            (self.root / "requests/request_s01_sh010_t01_v01.json").read_text()
        )
        self.assertEqual(written["request_sha256"], result["request_sha256"])

    def test_replace_unregistered_refuses_a_registered_asset(self) -> None:
        _, dry = self.run_cli(self.argv())
        self.write_review(dry["request_sha256"])
        code, _ = self.run_cli(self.register_args())
        self.assertEqual(code, 0)
        before = (self.root / "requests/request_s01_sh010_t01_v01.json").read_bytes()
        (self.root / self.prompt).write_text(
            "@Image 1 walks as in @Video 1 and carefully lifts @Image 2.\n"
        )
        code, result = self.run_cli(self.argv("--write", "--replace-unregistered"))
        self.assertEqual(code, 1)
        self.assertIn("already registered", json.dumps(result))
        after = (self.root / "requests/request_s01_sh010_t01_v01.json").read_bytes()
        self.assertEqual(before, after)

    def test_adopt_registers_an_already_submitted_job_as_acknowledged(self) -> None:
        _, dry = self.run_cli(self.argv())
        self.write_review(dry["request_sha256"])
        code, result = self.run_cli(
            self.register_args("--adopt-provider-task-id", "job-123")
        )
        self.assertEqual(code, 0, result)
        record = json.loads((self.root / "task_ids.json").read_text())["tasks"][0]
        self.assertEqual(record["submission_status"], "acknowledged")
        self.assertEqual(record["provider_task_id"], "job-123")
        self.assertEqual(record["provider_status"], "submitted")

    def board_argv(self, *extra: str) -> list[str]:
        board = "scenes/scene-01/s01_sh010/s01_sh010_p010_t01_v01.png"
        (self.root / board).write_bytes(b"panel image")
        (self.root / "elements/hero/prop.md").write_text(
            f"---\nselected_variant: {board}\n---\n"
        )
        old = "elements/hero/prop_hero_v01.png:reference_image:elements/hero/prop.md:selected_variant"
        return [
            f"{board}:reference_image:elements/hero/prop.md:selected_variant"
            if item == old
            else item
            for item in self.argv(*extra)
        ]

    def test_a_storyboard_panel_reference_blocks_a_new_registration(self) -> None:
        code, result = self.run_cli(self.board_argv())
        self.assertEqual(code, 1)
        self.write_review(result["request_sha256"])
        code, result = self.run_cli(
            self.board_argv(
                "--write",
                "--register",
                "--review",
                "reviews/review_s01_sh010_t01_v01.json",
                "--capabilities",
                "capabilities/seedance-2-5.json",
                "--required-rule",
                "references.ordered_bindings",
            )
        )
        self.assertEqual(code, 1)
        self.assertIn("board.animatic_review_only", json.dumps(result))
        self.assertFalse((self.root / "task_ids.json").exists())

    def test_adopting_a_submitted_job_with_a_storyboard_reference_still_works(
        self,
    ) -> None:
        _, dry = self.run_cli(self.board_argv())
        self.write_review(dry["request_sha256"])
        code, result = self.run_cli(
            self.board_argv(
                "--write",
                "--register",
                "--review",
                "reviews/review_s01_sh010_t01_v01.json",
                "--capabilities",
                "capabilities/seedance-2-5.json",
                "--required-rule",
                "references.ordered_bindings",
                "--adopt-provider-task-id",
                "job-123",
            )
        )
        self.assertEqual(code, 0, result)
        record = json.loads((self.root / "task_ids.json").read_text())["tasks"][0]
        self.assertEqual(record["submission_status"], "acknowledged")
        self.assertEqual(record["provider_task_id"], "job-123")

    def test_adopt_terminal_records_a_finished_job(self) -> None:
        _, dry = self.run_cli(self.argv())
        self.write_review(dry["request_sha256"])
        code, result = self.run_cli(
            self.register_args(
                "--adopt-provider-task-id", "job-123", "--adopt-terminal",
                "--adopt-provider-status", "succeeded",
            )
        )
        self.assertEqual(code, 0, result)
        record = json.loads((self.root / "task_ids.json").read_text())["tasks"][0]
        self.assertEqual(record["submission_status"], "terminal")
        self.assertEqual(record["provider_status"], "succeeded")

    def test_adopt_still_needs_a_review_that_matches_the_request(self) -> None:
        self.write_review("0" * 64)
        code, result = self.run_cli(
            self.register_args("--adopt-provider-task-id", "job-123")
        )
        self.assertEqual(code, 1)
        self.assertIn("review.complete_evidence", json.dumps(result))
        self.assertFalse((self.root / "task_ids.json").exists())

    def test_adopt_options_need_register_and_a_task_id(self) -> None:
        for extra in (
            ["--adopt-provider-task-id", "job-1"],
            ["--adopt-terminal"],
            ["--adopt-provider-status", "completed"],
        ):
            with (
                self.assertRaises(SystemExit),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                self.run_cli(self.argv("--write", *extra))
        with (
            self.assertRaises(SystemExit),
            contextlib.redirect_stderr(io.StringIO()),
        ):
            self.run_cli(self.register_args("--adopt-terminal"))

    def test_register_rejects_stale_review_before_writing(self) -> None:
        self.write_review("0" * 64)
        code, result = self.run_cli(
            self.argv(
                "--write",
                "--register",
                "--review",
                "reviews/review_s01_sh010_t01_v01.json",
                "--capabilities",
                "capabilities/seedance-2-5.json",
            )
        )
        self.assertEqual(code, 1)
        self.assertIn(
            "review.complete_evidence", [f["rule_id"] for f in result["findings"]]
        )
        self.assertFalse((self.root / "requests").exists())
        self.assertFalse((self.root / "task_ids.json").exists())

    def test_text_only_request_and_model_family(self) -> None:
        (self.root / "library").mkdir()
        (self.root / "library/prompt_amb_market_v01.md").write_text(
            "Market ambience.\n"
        )
        code, result = self.run_cli(
            [
                "--project",
                str(self.root),
                "--asset",
                "amb_market_v01",
                "--prompt",
                "library/prompt_amb_market_v01.md",
                "--model",
                "seed-audio-1.0",
                "--operation",
                "generate",
                "--expected-output",
                "library/amb_market_v01.wav",
                "--operation-id",
                "seedaudio-amb-market-v01",
            ]
        )
        self.assertEqual(code, 0, result)
        self.assertEqual(result["request"]["references"], [])
        self.assertEqual(result["request"]["operation_id"], "seedaudio-amb-market-v01")
        self.assertEqual(
            MODULE.model_family("dola-seedream-5-0-pro-260628"), "seedream50pro"
        )

    def v2_argv(self, *extra: str) -> list[str]:
        (self.root / self.prompt).write_text("@Image 1 waves.\n")
        argv = self.argv(*extra)
        for _ in range(2):
            index = argv.index("--ref", argv.index("--ref") + 1)
            del argv[index : index + 2]
        return argv

    def record_selection(self) -> None:
        (self.root / "project.md").write_text(
            "---\napproval_mode: approve_for_me\n---\n# Demo\n"
        )
        generator = ROOT / ".agents/skills/showcase-html/scripts/generate_showcase.py"
        initialized = subprocess.run(
            [sys.executable, str(generator), str(self.root), "--init"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(
            initialized.returncode, 0, initialized.stdout + initialized.stderr
        )
        image = "elements/hero/char_hero_v01.png"
        project_sha = sha((self.root / "project.md").read_bytes())
        review = {
            "schema_version": 1,
            "artifact_path": image,
            "artifact_sha256": sha(b"hero image"),
            "status": "pass",
            "inspection_method": "direct image inspection",
            "coverage": "full image",
            "checks": [
                {"criterion": "identity", "status": "pass", "evidence": "Clear"}
            ],
            "observations": ["Complete"],
            "limitations": [],
            "recommendation": "Select",
        }
        (self.root / "reviews").mkdir(exist_ok=True)
        review_bytes = json.dumps(review).encode()
        (self.root / "reviews/candidate_hero.json").write_bytes(review_bytes)
        decision = {
            "schema_version": 1,
            "decision_id": "hero-select",
            "decision_type": "variant_selection",
            "asset_id": "char_hero",
            "subject_path": image,
            "selected_variant": "char_hero_v01.png",
            "selected_sha256": sha(b"hero image"),
            "actor": "agent",
            "approval_mode": "approve_for_me",
            "project_sha256": project_sha,
            "result": "approved",
            "review_path": "reviews/candidate_hero.json",
            "review_sha256": sha(review_bytes),
            "upstream_sha256": {},
            "reason": "Passing option",
            "decided_at": "2026-09-24T00:00:00Z",
        }
        (self.root / "decisions").mkdir()
        decision_bytes = json.dumps(decision).encode()
        (self.root / "decisions/hero-select.json").write_bytes(decision_bytes)
        evidence = {
            "decision_id": "hero-select",
            "decision_path": "decisions/hero-select.json",
            "decision_sha256": sha(decision_bytes),
            "review_path": "reviews/candidate_hero.json",
            "review_sha256": sha(review_bytes),
            "selected_sha256": sha(b"hero image"),
            "actor": "agent",
            "approval_mode": "approve_for_me",
        }
        (self.root / "elements/hero/character.md").write_text(
            "---\nselected_variant: char_hero_v01.png\nstatus: approved\n"
            "selection_evidence:\n"
            + "".join(f"  {key}: {value}\n" for key, value in evidence.items())
            + "---\n"
        )

    def test_v2_build_uses_canvas_contract_and_manifest_evidence(self) -> None:
        self.record_selection()
        code, result = self.run_cli(self.v2_argv())
        self.assertEqual(code, 0, result)
        request = result["request"]
        self.assertEqual(request["schema_version"], 2)
        self.assertEqual(request["approval_mode"], "approve_for_me")
        self.assertEqual(
            request["project_sha256"], sha((self.root / "project.md").read_bytes())
        )
        evidence = request["references"][0]["approval_evidence"]
        self.assertEqual(evidence["decision_path"], "decisions/hero-select.json")
        self.assertEqual(evidence["selected_sha256"], sha(b"hero image"))
        self.assertEqual(
            request["request_sha256"],
            validation.compute_request_hash(
                (self.root / self.prompt).read_bytes(),
                request["references"],
                request["model"],
                request["operation"],
                request["params"],
                approval_mode=request["approval_mode"],
                project_sha256=request["project_sha256"],
            ),
        )
        code, result = self.run_cli(self.v2_argv("--schema-version", "1"))
        self.assertEqual(code, 0, result)
        self.assertEqual(result["request"]["schema_version"], 1)

    def test_v2_register_on_canvas_v1_project(self) -> None:
        self.record_selection()
        _, dry = self.run_cli(self.v2_argv())
        self.write_review(dry["request_sha256"])
        code, result = self.run_cli(
            self.v2_argv(
                "--write",
                "--register",
                "--review",
                "reviews/review_s01_sh010_t01_v01.json",
                "--capabilities",
                "capabilities/seedance-2-5.json",
                "--required-rule",
                "references.ordered_bindings",
            )
        )
        self.assertEqual(code, 0, result)
        tasks = json.loads((self.root / "task_ids.json").read_text())["tasks"]
        self.assertEqual(tasks, [dry["request"]])
        self.assertEqual(tasks[0]["schema_version"], 2)

    def register_argv(self) -> list[str]:
        return self.v2_argv(
            "--write",
            "--register",
            "--review",
            "reviews/review_s01_sh010_t01_v01.json",
            "--capabilities",
            "capabilities/seedance-2-5.json",
        )

    def test_stale_canvas_blocks_register_with_regeneration_hint(self) -> None:
        self.record_selection()
        _, dry = self.run_cli(self.v2_argv())
        self.write_review(dry["request_sha256"])
        (self.root / "index.html").unlink()
        code, result = self.run_cli(self.register_argv())
        self.assertEqual(code, 1)
        canvas = [
            f for f in result["findings"] if f["rule_id"] == "approval.current_canvas"
        ]
        self.assertEqual(len(canvas), 1, result)
        self.assertIn("--stage brief-development", canvas[0]["message"])
        self.assertFalse((self.root / "requests").exists())
        self.assertFalse((self.root / "task_ids.json").exists())

    def test_explicit_project_mode_selects_v2(self) -> None:
        self.record_selection()
        (self.root / "showcase.json").unlink()
        code, result = self.run_cli(self.v2_argv())
        self.assertEqual(code, 0, result)
        self.assertEqual(result["request"]["schema_version"], 2)
        _, dry = self.run_cli(self.v2_argv())
        self.write_review(dry["request_sha256"])
        code, result = self.run_cli(self.register_argv())
        self.assertEqual(code, 1)
        self.assertIn(
            "approval.current_canvas", [f["rule_id"] for f in result["findings"]]
        )
        self.assertIn("--init", result["findings"][-1]["message"])

    def test_v2_register_on_studio_project_needs_no_canvas(self) -> None:
        self.record_selection()
        _, dry = self.run_cli(self.v2_argv())
        self.write_review(dry["request_sha256"])
        (self.root / "showcase.json").unlink()
        (self.root / "index.html").unlink()
        (self.root / "studio").mkdir()
        code, result = self.run_cli(self.register_argv())
        self.assertEqual(code, 0, result)
        tasks = json.loads((self.root / "task_ids.json").read_text())["tasks"]
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["schema_version"], 2)
        self.assertEqual(tasks[0]["submission_status"], "prepared")

    def test_v2_missing_selection_evidence_is_actionable(self) -> None:
        (self.root / "project.md").write_text(
            "---\napproval_mode: ask_for_approval\n---\n# Demo\n"
        )
        code, result = self.run_cli(self.v2_argv("--write"))
        self.assertEqual(code, 1)
        message = result["findings"][0]["message"]
        self.assertIn("elements/hero/character.md has no structured", message)
        self.assertIn("--ref-legacy elements/hero/char_hero_v01.png=", message)
        self.assertFalse((self.root / "requests").exists())

    def test_v2_legacy_selection_uses_audit_log(self) -> None:
        (self.root / "showcase.json").write_text(
            json.dumps({"canvas": {"approvalContractVersion": 1}})
        )
        (self.root / "elements/hero/character.md").write_text(
            "---\nselected_variant: char_hero_v01.png\nstatus: approved\n---\n"
        )
        (self.root / "selection.log").write_text(
            json.dumps({"selections": {"char_hero": "char_hero_v01.png"}}) + "\n"
        )
        code, result = self.run_cli(
            self.v2_argv("--ref-legacy", "elements/hero/char_hero_v01.png=char_hero")
        )
        self.assertEqual(code, 0, result)
        evidence = result["request"]["references"][0]["approval_evidence"]
        self.assertEqual(evidence["evidence_type"], "legacy")
        self.assertEqual(
            evidence["audit_sha256"],
            sha((self.root / "selection.log").read_bytes()),
        )


if __name__ == "__main__":
    unittest.main()
