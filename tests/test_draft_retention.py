import copy
import json
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

import test_request_validation as fixtures

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".agents/scripts"))
import operation_store

ROOT = Path(__file__).resolve().parents[1]


class DraftRetentionTests(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.RequestValidationTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.root = self.fixture.root
        self.request = self.fixture.request
        self.caps = self.fixture.caps
        self.request["model"] = self.caps["model"] = fixtures.DRAFT_MODEL
        self.request["params"] = {"resolution": "480p", "draft": True}
        self.request["extensions"] = {"expected_output": "draft-one.mp4"}
        self.caps["parameters"] = {
            "resolution": {"enum": ["480p", "1080p"]},
            "draft": {"type": "boolean"},
            "draft_task_id": {"type": "string"},
        }
        self.fixture.rehash()
        self.path = self.root / "task_ids.json"
        operation_store.prepare_operation(self.root, self.request, self.caps, None, [])
        self.transition("prepared", "submitting")

    def transition(self, expected, target, **changes):
        operation_store.transition_operation(
            self.root, self.request["operation_id"], expected, target, **changes
        )

    def records(self):
        return operation_store.read_registry(self.path)["tasks"]

    def acknowledge(self):
        self.transition(
            "submitting", "acknowledged",
            provider_task_id="draft-task-one", provider_status="queued",
        )

    def second_attempt(self):
        request = copy.deepcopy(self.request)
        request.update(operation_id="retry-operation", asset_id="retry-asset")
        request["extensions"]["expected_output"] = "draft-two.mp4"
        operation_store.prepare_operation(self.root, request, self.caps, None, [])
        operation_store.transition_operation(
            self.root, request["operation_id"], "prepared", "submitting"
        )
        return request

    def test_invalid_returned_ids_never_change_the_registry(self):
        for task_id in (None, "", " ", "\t\n", False, 0, [], {}):
            for target in ("acknowledged", "terminal"):
                with self.subTest(task_id=task_id, target=target):
                    before = self.path.read_bytes()
                    with self.assertRaises(ValueError):
                        self.transition(
                            "submitting", target, provider_task_id=task_id,
                            provider_status="failed",
                        )
                    self.assertEqual(self.path.read_bytes(), before)

    def test_terminal_update_cannot_erase_or_replace_saved_id(self):
        self.acknowledge()
        for task_id in ("", " ", False, "different-task"):
            with self.subTest(task_id=task_id):
                before = self.path.read_bytes()
                with self.assertRaises(ValueError):
                    self.transition(
                        "acknowledged", "terminal", provider_task_id=task_id,
                        provider_status="moderation_rejected",
                    )
                self.assertEqual(self.path.read_bytes(), before)
        self.transition("acknowledged", "terminal", provider_status="moderation_rejected")
        self.assertEqual(self.records()[0]["provider_task_id"], "draft-task-one")

    def test_terminal_requires_a_known_id_and_definitive_result(self):
        with self.assertRaises(ValueError):
            self.transition("submitting", "terminal", provider_status="failed")
        self.acknowledge()
        for status in (None, "", " ", "completed", "running", "unknown"):
            with self.subTest(status=status):
                before = self.path.read_bytes()
                with self.assertRaises(ValueError):
                    self.transition("acknowledged", "terminal", provider_status=status)
                self.assertEqual(self.path.read_bytes(), before)

    def test_acknowledgment_survives_repeated_poll_updates_and_changed_review_inputs(self):
        (self.root / "prompt.md").write_text("Later creative revision.\n")
        (self.root / "image.png").unlink()
        (self.root / "project.md").write_text("---\nreview_mode: invalid\n---\n")
        self.acknowledge()
        saved = self.records()[0]
        self.assertEqual(saved["provider_task_id"], "draft-task-one")
        self.assertEqual(saved["review_status"], "not_started")
        self.transition("acknowledged", "acknowledged")
        self.assertEqual(self.records()[0], saved)
        self.transition("acknowledged", "acknowledged", provider_status="running")
        self.transition("acknowledged", "terminal", provider_status="failed")
        current = self.records()[0]
        self.assertEqual(current, {
            **saved, "submission_status": "terminal", "provider_status": "failed",
        })

    def test_unknown_acceptance_recovers_same_id_without_resubmission(self):
        self.transition("submitting", "submission_unknown")
        self.transition(
            "submission_unknown", "acknowledged", provider_task_id="recovered-task"
        )
        self.transition("acknowledged", "acknowledged", provider_task_id="recovered-task")
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            self.transition("acknowledged", "submitting")
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(self.records()[0]["provider_task_id"], "recovered-task")

    def test_failed_rejected_and_superseded_attempts_remain_when_retry_is_added(self):
        self.acknowledge()
        self.transition("acknowledged", "terminal", provider_status="failed")
        document = json.loads(self.path.read_text())
        document["tasks"][0]["review_status"] = "rejected"
        document["tasks"][0]["extensions"]["superseded_by"] = "retry-operation"
        self.path.write_text(json.dumps(document))
        original = self.records()[0]
        retry = self.second_attempt()
        operation_store.transition_operation(
            self.root, retry["operation_id"], "submitting", "acknowledged",
            provider_task_id="draft-task-two",
        )
        self.assertEqual(self.records()[0], original)
        self.assertEqual(
            [record["provider_task_id"] for record in self.records()],
            ["draft-task-one", "draft-task-two"],
        )
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            operation_store.prepare_operation(
                self.root, self.request, self.caps, None, []
            )
        with self.assertRaises(ValueError):
            self.transition("terminal", "submitting")
        self.assertEqual(self.path.read_bytes(), before)

    def test_same_provider_id_cannot_be_attached_to_another_operation(self):
        self.acknowledge()
        retry = self.second_attempt()
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            operation_store.transition_operation(
                self.root, retry["operation_id"], "submitting", "acknowledged",
                provider_task_id="draft-task-one",
            )
        self.assertEqual(self.path.read_bytes(), before)

    def test_concurrent_different_ids_for_one_operation_have_one_winner(self):
        def acknowledge(task_id):
            try:
                self.transition(
                    "submitting", "acknowledged", provider_task_id=task_id
                )
                return task_id
            except ValueError:
                return None

        with ThreadPoolExecutor(max_workers=2) as workers:
            results = list(workers.map(acknowledge, ("draft-a", "draft-b")))
        winners = [result for result in results if result is not None]
        self.assertEqual(len(winners), 1)
        self.assertEqual(self.records()[0]["provider_task_id"], winners[0])

    def test_concurrent_operations_cannot_claim_same_provider_id(self):
        retry = self.second_attempt()

        def acknowledge(operation_id):
            try:
                operation_store.transition_operation(
                    self.root, operation_id, "submitting", "acknowledged",
                    provider_task_id="shared-draft-task",
                )
                return True
            except ValueError:
                return False

        with ThreadPoolExecutor(max_workers=2) as workers:
            results = list(workers.map(
                acknowledge, (self.request["operation_id"], retry["operation_id"])
            ))
        self.assertEqual(sorted(results), [False, True])
        self.assertEqual(
            sum(record["provider_task_id"] == "shared-draft-task"
                for record in self.records()), 1,
        )

    def test_failed_acknowledgment_write_can_retry_saving_without_resubmitting(self):
        before = self.path.read_bytes()
        with (
            patch.object(operation_store.os, "replace", side_effect=OSError("disk error")),
            self.assertRaises(OSError),
        ):
            self.acknowledge()
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.root.glob(".task_ids-*.tmp")), [])
        self.acknowledge()
        self.assertEqual(self.records()[0]["provider_task_id"], "draft-task-one")

    def test_final_operation_retains_selected_draft_lineage_and_original_record(self):
        self.acknowledge()
        self.transition("acknowledged", "terminal", provider_status="succeeded")
        self.fixture.select_draft_take()
        decision_path = self.root / "decisions/draft-choice.json"
        decision = json.loads(decision_path.read_text())
        decision.update(
            asset_id=self.request["asset_id"], subject_path="draft-one.mp4",
            selected_variant="draft-one.mp4",
        )
        (self.root / "draft.mp4").rename(self.root / "draft-one.mp4")
        review_path = self.root / "draft_review.json"
        review = json.loads(review_path.read_text())
        review["artifact_path"] = "draft-one.mp4"
        review_path.write_text(json.dumps(review))
        decision["review_sha256"] = self.fixture.hash("draft_review.json")
        decision_path.write_text(json.dumps(decision))
        original = self.records()[0]
        final = copy.deepcopy(self.request)
        final.update(operation_id="final-operation", asset_id="final-asset")
        final["params"] = {"draft_task_id": "draft-task-one", "resolution": "1080p"}
        final["extensions"]["expected_output"] = "final.mp4"
        final["request_sha256"] = fixtures.validation.compute_request_hash(
            (self.root / final["prompt_file"]).read_bytes(), final["references"],
            final["model"], final["operation"], final["params"],
        )
        operation_store.prepare_operation(self.root, final, self.caps, None, [])
        operation_store.transition_operation(
            self.root, final["operation_id"], "prepared", "submitting"
        )
        operation_store.transition_operation(
            self.root, final["operation_id"], "submitting", "acknowledged",
            provider_task_id="final-task",
        )
        self.assertEqual(self.records()[0], original)
        self.assertEqual(self.records()[1]["params"]["draft_task_id"], "draft-task-one")
        self.assertEqual(self.records()[1]["provider_task_id"], "final-task")
        self.assertEqual(self.records()[1]["review_status"], "not_started")

    def test_promotion_refuses_ambiguous_historical_ids_without_rewriting_them(self):
        self.fixture.promote()
        document = json.loads(self.path.read_text())
        duplicate = copy.deepcopy(document["tasks"][0])
        duplicate.update(operation_id="another-draft", asset_id="another-asset")
        document["tasks"].append(duplicate)
        self.path.write_text(json.dumps(document))
        before = self.path.read_bytes()
        self.assertTrue(fixtures.validation.draft_promotion_findings(
            self.root, self.fixture.request
        ))
        self.assertEqual(self.path.read_bytes(), before)

    def test_retained_rejected_draft_cannot_promote_using_an_earlier_selection(self):
        self.fixture.promote(review_status="rejected")
        self.fixture.select_draft_take()
        before = self.path.read_bytes()
        self.assertTrue(fixtures.validation.draft_promotion_findings(
            self.root, self.fixture.request
        ))
        self.assertEqual(self.path.read_bytes(), before)

    def test_transition_cli_saves_acknowledgment_then_failure_and_rejects_replacement(self):
        command = [
            sys.executable, str(ROOT / ".agents/scripts/operation_store.py"),
            "transition", "--project", str(self.root),
            "--operation-id", self.request["operation_id"],
        ]
        result = subprocess.run(command + [
            "--expected-status", "submitting", "--new-status", "acknowledged",
            "--provider-task-id", "cli-draft",
        ], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(json.loads(result.stdout)["ok"])
        self.assertEqual(self.records()[0]["provider_task_id"], "cli-draft")
        before = self.path.read_bytes()
        result = subprocess.run(command + [
            "--expected-status", "acknowledged", "--new-status", "terminal",
            "--provider-task-id", "", "--provider-status", "failed",
        ], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertFalse(json.loads(result.stdout)["ok"])
        self.assertEqual(self.path.read_bytes(), before)
        result = subprocess.run(command + [
            "--expected-status", "acknowledged", "--new-status", "terminal",
            "--provider-status", "failed",
        ], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(self.records()[0]["provider_task_id"], "cli-draft")
        self.assertEqual(self.records()[0]["provider_status"], "failed")


if __name__ == "__main__":
    unittest.main()
