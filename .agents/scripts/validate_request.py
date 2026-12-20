from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.parse import unquote

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from referencing import Registry
from referencing.exceptions import Unresolvable
from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

SCHEMA_ROOT = Path(__file__).resolve().parents[1] / "contracts/schemas"
BOARD_DIRECTORY = re.compile(r"(?:^|/)scenes/scene-\d{2}/board/", re.IGNORECASE)
BOARD_FILE = re.compile(
    r"^s\d{2}_(?:"
    r"sh\d{3}_p\d{3}_t\d{2}_v\d{2}\.(?:png|jpe?g|webp)"
    r"|sh\d{3}_board_t\d{2}_v\d{2}\.(?:png|jpe?g|webp)"
    r"|sheet_pg\d{2}_v\d{2}\.[a-z0-9]+"
    r"|overview_v\d{2}\.[a-z0-9]+"
    r"|animatic_v\d{2}\.[a-z0-9]+"
    r")$",
    re.IGNORECASE,
)
BOARD_EXEMPT_MODEL = re.compile(r"(?:^|-)seedream(?:-|$)")
NATIVE_DRAFT_MODELS = frozenset(
    {"dreamina-seedance-2-5-260628", "dreamina-seedance-2-5-premium-260915"}
)
LEGACY_SEEDANCE_MODELS = NATIVE_DRAFT_MODELS | frozenset(
    {
        "dreamina-seedance-2-0-260128",
        "dreamina-seedance-2-0-fast-260128",
        "dreamina-seedance-2-0-mini-260615",
    }
)
VIDEO_OPERATIONS = frozenset(
    {"generate", "edit", "extend", "generate_variations"}
)
EXECUTION_STAGES = (
    "ordinary_preview", "ordinary_final", "direct_final", "native_draft", "promotion"
)
PROMOTION_PARAMETERS = frozenset(
    {
        "draft_task_id",
        "resolution",
        "watermark",
        "return_last_frame",
        "execution_expires_after",
        "priority",
        "safety_identifier",
    }
)


def file_sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def is_board_artifact(path: str) -> bool:
    normalized = path.replace("\\", "/")
    return bool(
        BOARD_DIRECTORY.search(normalized)
        or BOARD_FILE.match(normalized.rsplit("/", 1)[-1])
    )


def board_guard_applies(model: str, allow_board_references: bool) -> bool:
    name = model.lower()
    exempt = bool(BOARD_EXEMPT_MODEL.search(name)) and "seedance" not in name
    return not allow_board_references and not exempt


@dataclass(frozen=True)
class Finding:
    rule_id: str
    message: str
    path: str = ""
    severity: str = "error"
    line: int = 0


@dataclass(frozen=True)
class RecoveryDecision:
    action: str
    task_id: str | None = None
    reason: str = ""


def contained_path(root: Path, value: str) -> Path:
    if (
        not isinstance(value, str)
        or not value
        or Path(value).is_absolute()
        or ".." in Path(value).parts
    ):
        raise ValueError("Expected a project-relative path without traversal")
    path = (root / value).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError("Path must resolve to an existing file within the project")
    return path


def schema_findings(value: Any, name: str) -> list[Finding]:
    schema = json.loads((SCHEMA_ROOT / name).read_text())
    if name == "generation-request.schema.json" and isinstance(value, dict):
        version = value.get("schema_version")
        if version in (1, 2):
            schema = schema["$defs"][f"requestV{version}"]
    return [
        Finding("schema.valid", error.message, ".".join(map(str, error.path)))
        for error in Draft202012Validator(
            schema, format_checker=FormatChecker()
        ).iter_errors(value)
    ]


def compute_request_hash(
    prompt_bytes: bytes,
    references: list[dict[str, Any]],
    model: str,
    operation: str,
    params: dict[str, Any],
    *,
    approval_mode: str | None = None,
    project_sha256: str | None = None,
    capability_profile: Any = None,
    execution_stage: str | None = None,
) -> str:
    body: dict[str, Any] = {
        "prompt_sha256": hashlib.sha256(prompt_bytes).hexdigest(),
        "model": model,
        "operation": operation,
        "params": params,
        "references": [
            {key: ref.get(key) for key in ("sha256", "role", "binding")}
            for ref in references
        ],
    }
    if approval_mode is not None or project_sha256 is not None:
        body["approval_mode"] = approval_mode
        body["project_sha256"] = project_sha256
        body["references"] = [
            {
                key: ref.get(key)
                for key in ("sha256", "role", "binding", "approval_evidence")
            }
            for ref in references
        ]
    if capability_profile is not None:
        body["capability_profile"] = capability_profile
    if execution_stage is not None:
        body["execution_stage"] = execution_stage
    return hashlib.sha256(
        json.dumps(
            body,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode()
    ).hexdigest()


def parse_frontmatter(text: str) -> dict[str, Any]:
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        raise ValueError("Expected YAML frontmatter")
    metadata = YAML(typ="safe").load(match.group(1))
    if not isinstance(metadata, dict):
        raise TypeError("Expected frontmatter mapping")
    return metadata


def frontmatter(root: Path, relative: str) -> dict[str, Any]:
    return parse_frontmatter(contained_path(root, relative).read_text())


def project_review_mode(root: Path) -> str:
    path = root / "project.md"
    if not path.exists() and not path.is_symlink():
        return "default"
    text = contained_path(root, "project.md").read_text(encoding="utf-8")
    metadata = parse_frontmatter(text) if text.startswith("---") else {}
    mode = metadata.get("review_mode", "default")
    if mode not in ("default", "strict"):
        raise ValueError("Invalid project review mode; expected default or strict")
    return mode


def project_mode_snapshot(root: Path) -> tuple[str, str]:
    path = contained_path(root, "project.md")
    content = path.read_bytes()
    text = content.decode("utf-8")
    metadata = parse_frontmatter(text) if text.startswith("---") else {}
    mode = metadata.get("approval_mode", "approve_for_me")
    if mode not in ("approve_for_me", "ask_for_approval"):
        raise ValueError("Invalid project approval mode")
    return mode, hashlib.sha256(content).hexdigest()


def project_mode_findings(root: Path, request: dict[str, Any]) -> list[Finding]:
    if request["schema_version"] != 2:
        path = root / "project.md"
        if not path.exists() and not path.is_symlink():
            return []
        try:
            text = contained_path(root, "project.md").read_text(encoding="utf-8")
            metadata = parse_frontmatter(text) if text.startswith("---") else {}
        except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
            return [Finding("approval.current_mode", str(error), "project.md")]
        if "review_mode" in metadata:
            return [
                Finding(
                    "approval.current_mode",
                    "Explicit review mode requires a version-2 generation request",
                    "project.md",
                )
            ]
        return []
    try:
        mode, digest = project_mode_snapshot(root)
    except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
        return [Finding("approval.current_mode", str(error), "project.md")]
    if request["approval_mode"] != mode or request["project_sha256"] != digest:
        return [
            Finding(
                "approval.current_mode",
                "Project approval mode or project.md changed after request preparation",
                "project.md",
            )
        ]
    return []


def selected_manifest_value(
    metadata: dict[str, Any], evidence: dict[str, Any]
) -> str | None:
    field = evidence.get("field")
    if field not in ("selected_variant", "selected_variants"):
        return None
    selected = metadata.get(field)
    if field == "selected_variants":
        selected = (
            selected.get(evidence.get("key")) if isinstance(selected, dict) else None
        )
    return selected if isinstance(selected, str) and selected != "auto" else None


def approval_matches(root: Path, ref: dict[str, Any], target: Path) -> bool:
    evidence = ref.get("approval_evidence", {})
    try:
        manifest = contained_path(root, evidence.get("manifest", ""))
        metadata = frontmatter(root, evidence.get("manifest", ""))
        selected = selected_manifest_value(metadata, evidence)
        if (
            not isinstance(selected, str)
            or selected == "auto"
            or Path(selected).is_absolute()
            or ".." in Path(selected).parts
        ):
            return False
        return any(
            candidate.resolve() == target
            for candidate in (root / selected, manifest.parent / selected)
        )
    except (OSError, ValueError, TypeError, AttributeError, YAMLError):
        return False


def candidate_review_findings(
    root: Path, review: Any, subject_path: str, subject_sha256: str
) -> list[Finding]:
    findings = schema_findings(review, "candidate-review.schema.json")
    if findings:
        return findings
    if (
        review["artifact_path"] != subject_path
        or review["artifact_sha256"] != subject_sha256
        or review["status"] != "pass"
    ):
        findings.append(
            Finding(
                "approval.passing_review", "Review is stale, incomplete, or failing"
            )
        )
    if not any(check["status"] == "pass" for check in review["checks"]):
        findings.append(
            Finding("approval.passing_review", "Review has no passing check")
        )
    if any(check["status"] in ("fail", "incomplete") for check in review["checks"]):
        findings.append(
            Finding(
                "approval.passing_review",
                "Review contains a failed or incomplete check",
            )
        )
    method = review["inspection_method"].lower()
    suffix = Path(subject_path).suffix.lower()
    if suffix in (".mp4", ".mov", ".mkv", ".webm") and not any(
        word in method for word in ("playback", "temporal")
    ):
        findings.append(
            Finding("approval.inspection_method", "Video requires temporal inspection")
        )
    if suffix in (".wav", ".mp3", ".m4a", ".aac", ".flac") and "listen" not in method:
        findings.append(
            Finding("approval.inspection_method", "Audio requires listening evidence")
        )
    try:
        subject = contained_path(root, subject_path)
        if file_sha256(subject) != subject_sha256:
            findings.append(
                Finding(
                    "approval.selected_hash", "Selected artifact changed", subject_path
                )
            )
    except (ValueError, OSError) as error:
        findings.append(Finding("approval.selected_hash", str(error), subject_path))
    return findings


def studio_project(root: Path) -> bool:
    studio = root / "studio"
    canvas = root / "showcase.json"
    return (
        studio.is_dir()
        and not studio.is_symlink()
        and not canvas.exists()
        and not canvas.is_symlink()
    )


def decision_findings(
    root: Path, decision: Any, *, require_current_project: bool = False
) -> list[Finding]:
    findings = schema_findings(decision, "production-decision.schema.json")
    if findings:
        return findings
    authorization = decision.get("authorization") or {}
    if authorization.get("source") == "chat" and not studio_project(root):
        findings.append(
            Finding(
                "approval.authorization",
                "Chat authorization is valid only in a Studio project",
            )
        )
    if decision["result"] != "approved":
        findings.append(Finding("approval.decision_result", "Decision is not approved"))
    subject_sha256 = decision.get("selected_sha256", decision.get("subject_sha256"))
    try:
        subject = contained_path(root, decision["subject_path"])
        if file_sha256(subject) != subject_sha256:
            findings.append(
                Finding(
                    "approval.selected_hash",
                    "Selected artifact changed",
                    decision["subject_path"],
                )
            )
    except (ValueError, OSError) as error:
        findings.append(
            Finding("approval.selected_hash", str(error), decision["subject_path"])
        )
    try:
        review_path = contained_path(root, decision["review_path"])
        review_bytes = review_path.read_bytes()
        if hashlib.sha256(review_bytes).hexdigest() != decision["review_sha256"]:
            findings.append(
                Finding(
                    "approval.review_hash",
                    "Review file changed",
                    decision["review_path"],
                )
            )
        else:
            review = json.loads(review_bytes)
            findings.extend(
                candidate_review_findings(
                    root, review, decision["subject_path"], subject_sha256
                )
            )
    except (ValueError, OSError, UnicodeError, json.JSONDecodeError) as error:
        findings.append(
            Finding("approval.passing_review", str(error), decision["review_path"])
        )
    for path, digest in decision["upstream_sha256"].items():
        try:
            upstream = contained_path(root, path)
            if file_sha256(upstream) != digest:
                findings.append(
                    Finding("approval.upstream_hash", "Upstream artifact changed", path)
                )
        except (ValueError, OSError) as error:
            findings.append(Finding("approval.upstream_hash", str(error), path))
    if require_current_project:
        findings.extend(
            project_mode_findings(
                root,
                {
                    "schema_version": 2,
                    "approval_mode": decision["approval_mode"],
                    "project_sha256": decision["project_sha256"],
                },
            )
        )
    return findings


def approval_decision_findings(
    root: Path, ref: dict[str, Any], target: Path
) -> list[Finding]:
    evidence = ref["approval_evidence"]
    path = ref["path"]
    findings: list[Finding] = []
    if not approval_matches(root, ref, target):
        findings.append(
            Finding(
                "approval.selected_variant",
                "Reference does not match the manifest selection",
                path,
            )
        )
        return findings
    if evidence.get("evidence_type") == "legacy":
        return legacy_approval_findings(root, ref)
    try:
        metadata = frontmatter(root, evidence["manifest"])
        if (
            evidence["field"] == "selected_variant"
            and metadata.get("status") != "approved"
        ):
            findings.append(
                Finding(
                    "approval.manifest_status",
                    "Manifest selection is not approved",
                    evidence["manifest"],
                )
            )
        manifest_evidence = metadata.get("selection_evidence")
        if evidence["field"] == "selected_variants":
            manifest_evidence = (
                manifest_evidence.get(evidence["key"])
                if isinstance(manifest_evidence, dict)
                else None
            )
        expected = {
            key: evidence[key]
            for key in (
                "decision_id",
                "decision_path",
                "decision_sha256",
                "review_path",
                "review_sha256",
                "selected_sha256",
            )
        }
        if not isinstance(manifest_evidence, dict) or any(
            manifest_evidence.get(key) != value for key, value in expected.items()
        ):
            findings.append(
                Finding(
                    "approval.manifest_evidence",
                    "Manifest decision evidence differs from request",
                    evidence["manifest"],
                )
            )
        if evidence["decision_path"] != f"decisions/{evidence['decision_id']}.json":
            findings.append(
                Finding(
                    "approval.decision_path",
                    "Decision path does not match decision ID",
                    evidence["decision_path"],
                )
            )
            return findings
        decision_file = contained_path(root, evidence["decision_path"])
        content = decision_file.read_bytes()
        if hashlib.sha256(content).hexdigest() != evidence["decision_sha256"]:
            findings.append(
                Finding(
                    "approval.decision_hash",
                    "Decision file changed",
                    evidence["decision_path"],
                )
            )
            return findings
        decision = json.loads(content)
        findings.extend(decision_findings(root, decision))
        if schema_findings(decision, "production-decision.schema.json"):
            return findings
        if (
            decision["decision_id"] != evidence["decision_id"]
            or decision["decision_type"] != "variant_selection"
            or decision["subject_path"] != path
            or decision["selected_sha256"] != ref["sha256"]
            or decision["selected_sha256"] != evidence["selected_sha256"]
            or decision["selected_variant"]
            != selected_manifest_value(metadata, evidence)
            or decision["review_path"] != evidence["review_path"]
            or decision["review_sha256"] != evidence["review_sha256"]
            or (
                isinstance(manifest_evidence, dict)
                and (
                    manifest_evidence.get("actor") != decision["actor"]
                    or manifest_evidence.get("approval_mode")
                    != decision["approval_mode"]
                )
            )
        ):
            findings.append(
                Finding(
                    "approval.decision_binding",
                    "Decision does not match the selected reference",
                    path,
                )
            )
    except (
        ValueError,
        TypeError,
        OSError,
        UnicodeError,
        json.JSONDecodeError,
        YAMLError,
    ) as error:
        findings.append(Finding("approval.decision_binding", str(error), path))
    return findings


def legacy_approval_findings(root: Path, ref: dict[str, Any]) -> list[Finding]:
    evidence = ref["approval_evidence"]
    findings: list[Finding] = []
    if evidence["selected_sha256"] != ref["sha256"]:
        findings.append(
            Finding(
                "approval.selected_hash",
                "Legacy selection hash differs from reference",
                ref["path"],
            )
        )
    try:
        metadata = frontmatter(root, evidence["manifest"])
        if (
            evidence["field"] == "selected_variant"
            and metadata.get("status") != "approved"
        ):
            findings.append(
                Finding(
                    "approval.legacy_status",
                    "Legacy selection is not approved",
                    evidence["manifest"],
                )
            )
        selected = selected_manifest_value(metadata, evidence)
        audit_path = contained_path(root, evidence["audit_path"])
        audit_bytes = audit_path.read_bytes()
        if hashlib.sha256(audit_bytes).hexdigest() != evidence["audit_sha256"]:
            findings.append(
                Finding(
                    "approval.legacy_audit",
                    "Legacy audit log changed",
                    evidence["audit_path"],
                )
            )
        else:
            latest = None
            for line in audit_bytes.decode("utf-8").splitlines():
                event = json.loads(line)
                selections = event.get("selections", {})
                if (
                    isinstance(selections, dict)
                    and evidence["legacy_asset_id"] in selections
                ):
                    latest = selections[evidence["legacy_asset_id"]]
            if latest != selected:
                findings.append(
                    Finding(
                        "approval.legacy_audit",
                        "Legacy audit does not confirm the current selection",
                        evidence["audit_path"],
                    )
                )
    except (
        ValueError,
        TypeError,
        OSError,
        UnicodeError,
        json.JSONDecodeError,
        YAMLError,
    ) as error:
        findings.append(
            Finding("approval.legacy_audit", str(error), evidence["audit_path"])
        )
    return findings


def board_finding(path: str) -> Finding:
    return Finding(
        "board.animatic_review_only",
        "Storyboard panels, boards, sheets, overviews and animatics are planning artifacts, never generation inputs",
        path,
    )


def is_draft_promotion(params: Any) -> bool:
    task_id = params.get("draft_task_id") if isinstance(params, dict) else None
    return isinstance(task_id, str) and bool(task_id.strip())


def request_profile(request: dict[str, Any]) -> Any:
    return request.get("extensions", {}).get("capability_profile")


def execution_stage(request: dict[str, Any]) -> str | None:
    return request.get("extensions", {}).get("execution_stage")


def ordinary_final_intent(request: dict[str, Any]) -> Any:
    bound = request_profile(request)
    return bound.get("ordinary_final") if isinstance(bound, dict) else None


def capability_digest(evidence: Any) -> str:
    return hashlib.sha256(
        json.dumps(
            evidence, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            allow_nan=False,
        ).encode()
    ).hexdigest()


def profile_identity_findings(
    request: dict[str, Any], evidence: Any
) -> list[Finding]:
    bound = request_profile(request)
    if not isinstance(bound, dict) or not isinstance(bound.get("expected"), dict):
        return [Finding("model.profile_binding", "Missing independent destination binding")]
    expected = bound["expected"]
    findings: list[Finding] = []
    for field in ("provider", "tool_schema_revision"):
        value = expected.get(field)
        if not isinstance(value, str) or not value.strip() or evidence.get(field) != value:
            findings.append(Finding("model.profile_binding", f"Wrong expected {field}"))
    for field in ("model", "operation", "transport"):
        if evidence.get(field) != request.get(field):
            findings.append(Finding("model.profile_binding", f"Wrong request {field}"))
    if evidence.get("operations") != [request["operation"]]:
        findings.append(Finding("model.profile_binding", "Profile covers one exact operation"))
    try:
        if bound.get("sha256") != capability_digest(evidence):
            findings.append(Finding("model.profile_digest", "Capability evidence changed"))
        if bound.get("evidence") != evidence:
            findings.append(Finding("model.profile_digest", "Profile snapshot differs from evidence"))
        verified = datetime.fromisoformat(evidence["verified_at"])
        start = datetime.fromisoformat(evidence["valid_from"])
        end = datetime.fromisoformat(evidence["valid_until"])
        now = datetime.now(UTC)
        if not verified <= start <= now < end:
            findings.append(Finding("model.profile_validity", "Profile is expired, future or inconsistent"))
    except (ValueError, TypeError, KeyError) as error:
        findings.append(Finding("model.profile_validity", str(error)))
    return findings


def persisted_profile_findings(request: dict[str, Any]) -> list[Finding]:
    bound = request_profile(request)
    if bound is None:
        return []
    if not isinstance(bound, dict):
        return [Finding("model.profile_binding", "Profile binding must be an object")]
    evidence = bound.get("evidence")
    if not isinstance(evidence, dict) or evidence.get("schema_version") != 2:
        return [Finding("model.profile_binding", "Bound evidence must be version 2")]
    return capability_findings(request, evidence)


def video_stage_findings(
    request: dict[str, Any], evidence: dict[str, Any]
) -> list[Finding]:
    from seedance_constraints import constraint_error

    stage = execution_stage(request)
    params = request["params"]
    preview = evidence["preview"]
    native, promotion = preview["native_draft"], preview["promotion"]
    for controls in (params, preview["parameters"]):
        error = constraint_error(
            request["model"], request["operation"], controls, evidence,
            native=native is True, promotion=promotion is True,
        )
        if error:
            return [Finding("model.supported_mode", error)]
    if stage not in EXECUTION_STAGES:
        return [Finding("model.preview_unknown", "Select an explicit execution stage")]
    required = evidence.get("workspace_policy", {}).get("preview_required")
    if required is None:
        return [Finding("model.preview_unknown", "Missing explicit workspace preview policy")]
    if (stage == "ordinary_final") != ("ordinary_final" in request_profile(request)):
        return [Finding("model.preview_controls", "Stage must match ordinary-final selection")]
    if stage in ("native_draft", "promotion"):
        if native is not True:
            return [Finding("model.preview_unknown", "Native Draft support is not verified")]
        if stage == "promotion":
            if (promotion is not True or not is_draft_promotion(params)
                    or params.get("resolution") not in preview.get("promotion_resolutions", [])
                    or not preview.get("promotion_lifetime_seconds")):
                return [Finding("seedance.draft_promotion", "Verify promotion support, target, lifetime and task")]
            return []
        if "draft_task_id" in params or (
            "draft" in params
            and (params["draft"] is not True or preview["parameters"].get("draft") is not True)
        ):
            return [Finding("model.preview_controls", "Conflicting native Draft controls")]
    else:
        if preview.get("ordinary") is not True or native is not False or promotion is not False:
            return [Finding("model.preview_unknown", "Verify ordinary output and non-native preview mechanics")]
        if "draft" in params or "draft_task_id" in params:
            return [Finding("model.preview_controls", "Ordinary outputs cannot use Draft controls")]
        if stage == "direct_final" and required:
            return [Finding("model.preview_controls", "Workspace policy requires a selected preview")]
        if stage != "ordinary_preview":
            return []
    return preview_control_findings(params, preview["parameters"])


def preview_control_findings(params: dict[str, Any], controls: dict[str, Any]) -> list[Finding]:
    if not controls or any(
        key not in params or not Draft202012Validator({"const": value}).is_valid(params[key])
        for key, value in controls.items()
    ):
        return [Finding("model.preview_controls", "Request does not match verified preview controls")]
    return []


def is_video_operation(request: dict[str, Any]) -> bool:
    model = request["model"]
    if "seedance" in model.lower() and model not in LEGACY_SEEDANCE_MODELS:
        from seedance_constraints import VIDEO_VERBS

        return request["operation"] in VIDEO_VERBS
    return request["operation"] in VIDEO_OPERATIONS


def native_draft_findings(
    request: dict[str, Any], evidence: Any = None
) -> list[Finding]:
    bound = request_profile(request)
    if bound is not None:
        malformed = persisted_profile_findings(request)
        if malformed:
            return malformed
        evidence = bound["evidence"]
    legacy_native = request["model"] in NATIVE_DRAFT_MODELS
    seedance = "seedance" in request["model"].lower()
    stage = execution_stage(request)
    if seedance and not is_video_operation(request):
        return [Finding("model.supported_mode", "Select a supported Seedance operation, not a tool name")]
    if seedance and evidence is not None and "support" in evidence and evidence["support"] != "verified":
        return [Finding("model.supported_mode", "Seedance operation support is unresolved")]
    if seedance and request["model"] not in LEGACY_SEEDANCE_MODELS:
        if bound is None:
            return [Finding("model.profile_required", "New Seedance binding requires a verified operation profile")]
        return video_stage_findings(request, evidence)
    if stage is not None:
        expected = "promotion" if is_draft_promotion(request["params"]) else "native_draft"
        if not legacy_native or stage != expected:
            return [Finding("model.preview_controls", "Inapplicable or conflicting execution stage")]
    if request["operation"] not in VIDEO_OPERATIONS:
        return []
    if evidence is not None and evidence.get("schema_version") == 2:
        preview = evidence["preview"]
        if preview["native_draft"] is None or preview["promotion"] is None:
            return [Finding("model.preview_unknown", "Preview or promotion support is unknown")]
        if legacy_native and preview["native_draft"] is not True:
            return [Finding("seedance.draft_promotion", "Legacy native Draft policy conflicts with profile")]
        if is_draft_promotion(request["params"]):
            if not (legacy_native or preview["native_draft"] is True) or preview["promotion"] is not True:
                return [Finding("seedance.draft_promotion", "Ordinary previews are not promotable")]
            return []
        if isinstance(bound, dict) and "ordinary_final" in bound:
            if legacy_native or preview["native_draft"] is not False or preview["promotion"] is not False:
                return [Finding("seedance.ordinary_final", "Fresh ordinary finals require verified non-native mechanics")]
            if "draft" in request["params"] or "draft_task_id" in request["params"]:
                return [Finding("seedance.ordinary_final", "Ordinary finals cannot use Draft controls")]
            return []
        if errors := preview_control_findings(request["params"], preview["parameters"]):
            return errors
        if preview["native_draft"] is not True and (
            "draft" in request["params"] or "draft_task_id" in request["params"]
        ):
            return [Finding("model.preview_controls", "Non-native preview cannot use Draft controls")]
        if not legacy_native:
            return []
    if not legacy_native:
        return []
    params = request["params"]
    if is_draft_promotion(params):
        return []
    if params.get("draft") is True and params.get("resolution") == "480p":
        return []
    return [
        Finding(
            "seedance.draft_promotion",
            'New Seedance 2.5 requests require resolution="480p" and boolean '
            "draft=true in every review mode. A delivery target is not permission "
            "to skip native draft. Resolve capability or transport conflicts; "
            "never fall back to plain 480p.",
            "params",
        )
    ]


def ordinary_final_findings(root: Path, request: dict[str, Any]) -> list[Finding]:
    bound = request_profile(request)
    if not isinstance(bound, dict) or "ordinary_final" not in bound:
        return []
    try:
        intent = ordinary_final_intent(request)
        if (
            not isinstance(intent, dict)
            or set(intent) != {"source_operation_id", "source_request_sha256", "selection"}
            or not isinstance(intent["source_operation_id"], str)
            or not intent["source_operation_id"].strip()
            or not isinstance(intent["source_request_sha256"], str)
            or not re.fullmatch(r"[0-9a-f]{64}", intent["source_request_sha256"])
            or not isinstance(intent["selection"], dict)
        ):
            raise ValueError("Malformed ordinary-final intent")
        if not is_video_operation(request) or request["schema_version"] != 2:
            raise ValueError("Ordinary final requires a version-2 video request")
        if persisted_profile_findings(request) or native_draft_findings(request):
            raise ValueError("Ordinary final requires current non-native capability evidence")
        registry = json.loads(contained_path(root, "task_ids.json").read_text())
        if schema_findings(registry, "task-registry.schema.json"):
            raise ValueError("Task registry is invalid")
        sources = [task for task in registry["tasks"]
                   if task["operation_id"] == intent["source_operation_id"]]
        if len(sources) != 1:
            raise ValueError("Ordinary final requires one exact registered preview")
        source = sources[0]
        source_profile = request_profile(source)
        if (
            source["operation_id"] == request["operation_id"]
            or source["asset_id"] == request["asset_id"]
            or source["request_sha256"] != intent["source_request_sha256"]
            or source["submission_status"] != "terminal"
            or source["provider_status"] != "succeeded"
            or not source["provider_task_id"]
            or sum(task["provider_task_id"] == source["provider_task_id"]
                   for task in registry["tasks"]) != 1
            or source["review_status"] == "rejected"
            or not isinstance(source_profile, dict)
            or (execution_stage(request) == "ordinary_final"
                and execution_stage(source) != "ordinary_preview")
            or "ordinary_final" in source_profile
            or source_profile != {key: value for key, value in bound.items()
                                  if key != "ordinary_final"}
            or any(source[field] != request[field]
                   for field in ("model", "operation", "transport", "prompt_sha256"))
            or is_draft_promotion(source["params"])
            or persisted_profile_findings(source)
            or native_draft_findings(source)
            or draft_input_findings(root, source)
        ):
            raise ValueError("Ordinary-final source identity, success, preview controls or inputs changed")
        if [
            (ref["sha256"], ref["role"], ref["binding"]) for ref in request["references"]
        ] != [
            (ref["sha256"], ref["role"], ref["binding"]) for ref in source["references"]
        ]:
            raise ValueError("Ordinary final must retain the exact ordered preview references")
        output_controls = PROMOTION_PARAMETERS - {"draft_task_id"}
        if capability_digest({key: value for key, value in request["params"].items()
                              if key not in output_controls}) != capability_digest(
            {key: value for key, value in source["params"].items()
             if key not in output_controls}
        ):
            raise ValueError("Ordinary final may change only supported output controls")
        output = source.get("extensions", {}).get("expected_output")
        final_output = request.get("extensions", {}).get("expected_output")
        if (
            not isinstance(output, str)
            or not isinstance(final_output, str)
            or not final_output
            or Path(final_output).is_absolute()
            or ".." in Path(final_output).parts
        ):
            raise ValueError("Ordinary final needs a project-relative output identity")
        output_path = contained_path(root, output)
        final_path = (root / final_output).resolve()
        if (
            not final_path.is_relative_to(root.resolve())
            or final_path.is_dir()
            or final_path == output_path
            or (final_path.exists() and final_path.samefile(output_path))
        ):
            raise ValueError("Ordinary final needs a new output identity")
        selection = intent["selection"]
        if selection.get("evidence_type") == "legacy":
            raise ValueError("Ordinary final requires structured current selection evidence")
        reference = {
            "path": output,
            "sha256": selection.get("selected_sha256"),
            "role": "reference_video",
            "binding": "@Video 1",
            "approval_evidence": selection,
        }
        if schema_findings({**request, "references": [reference]},
                           "generation-request.schema.json"):
            raise ValueError("Malformed ordinary-final selection evidence")
        findings = approval_decision_findings(root, reference, output_path)
        decision = json.loads(contained_path(root, selection["decision_path"]).read_text())
        findings.extend(decision_findings(root, decision, require_current_project=True))
        if (
            decision.get("asset_id") != source["asset_id"]
            or decision.get("approval_mode") != request.get("approval_mode")
        ):
            raise ValueError("Ordinary-final selection does not match source asset or current authorization mode")
        return findings
    except (ValueError, TypeError, KeyError, OSError, UnicodeError, YAMLError) as error:
        return [Finding("seedance.ordinary_final", str(error), "task_ids.json")]


def draft_selected(root: Path, draft: dict[str, Any]) -> bool:
    if draft["review_status"] == "rejected":
        return False
    if draft["review_status"] == "approved":
        return True
    output = draft.get("extensions", {}).get("expected_output")
    for path in sorted((root / "decisions").glob("*.json")):
        decision = json.loads(
            contained_path(root, f"decisions/{path.name}").read_text()
        )
        if (
            isinstance(decision, dict)
            and decision.get("decision_type") == "variant_selection"
            and decision.get("subject_path") == output
            and not decision_findings(root, decision)
        ):
            return True
    return False


def draft_input_findings(root: Path, draft: dict[str, Any]) -> list[Finding]:
    if request_profile(draft) is None:
        return []
    try:
        prompt = contained_path(root, draft["prompt_file"]).read_bytes()
        digest = compute_request_hash(
            prompt, draft["references"], draft["model"], draft["operation"],
            draft["params"], approval_mode=draft.get("approval_mode"),
            project_sha256=draft.get("project_sha256"),
            capability_profile=request_profile(draft),
            execution_stage=execution_stage(draft),
        )
        if digest != draft["request_sha256"] or hashlib.sha256(prompt).hexdigest() != draft["prompt_sha256"]:
            return [Finding("seedance.draft_promotion_source", "Selected Draft inputs changed")]
        if execution_stage(draft) is not None and (changed := project_mode_findings(root, draft)):
            return changed
        return reference_findings(
            root, draft["references"], prompt.decode("utf-8"), draft["schema_version"],
            model=draft["model"],
        )
    except (OSError, ValueError, UnicodeError) as error:
        return [Finding("seedance.draft_promotion_source", str(error))]


def provider_creation_time(value: str) -> datetime:
    created = datetime.fromisoformat(value)
    if created.tzinfo is None or created > datetime.now(UTC):
        raise ValueError("Provider creation time must include a timezone and cannot be in the future")
    return created


def promotion_current(draft: dict[str, Any]) -> bool:
    created = draft.get("extensions", {}).get("provider_created_at")
    lifetime = request_profile(draft)["evidence"]["preview"].get("promotion_lifetime_seconds")
    if not created or not lifetime:
        return False
    age = (datetime.now(UTC) - provider_creation_time(created)).total_seconds()
    return bool(0 <= age < lifetime)


def draft_promotion_findings(root: Path, request: dict[str, Any]) -> list[Finding]:
    unsupported = sorted(set(request["params"]) - PROMOTION_PARAMETERS)
    if unsupported:
        return [
            Finding(
                "seedance.draft_promotion_source",
                "Draft promotion accepts only output settings; create a new native "
                f"Draft to change creative inputs: {', '.join(unsupported)}",
                "params",
            )
        ]
    task_id = request["params"]["draft_task_id"]
    try:
        registry = json.loads(contained_path(root, "task_ids.json").read_text())
        if schema_findings(registry, "task-registry.schema.json"):
            raise ValueError("Task registry is invalid")
        drafts = [task for task in registry["tasks"] if task["provider_task_id"] == task_id]
        if len(drafts) > 1:
            raise ValueError("draft_task_id must identify exactly one registered operation")
        draft = drafts[0] if drafts else None
        if draft is None:
            message = f"draft_task_id {task_id} names no registered operation"
        elif not (
            draft["model"] == request["model"]
            and draft["operation"] == request["operation"]
            and draft["transport"] == request["transport"]
            and (draft["model"] in NATIVE_DRAFT_MODELS or request_profile(draft) is not None)
        ):
            message = f"{draft['operation_id']} does not match the requested model, operation or transport"
        elif draft["submission_status"] != "terminal" or draft["provider_status"] != "succeeded":
            message = f"{draft['operation_id']} is not a successful terminal native Draft"
        elif request_profile(draft) != request_profile(request):
            message = "Promotion model/transport/profile must match the selected Draft"
        elif persisted_profile_findings(draft):
            message = "Selected Draft capability profile is invalid or expired"
        elif request_profile(draft) is not None and (
            request_profile(draft)["evidence"]["preview"]["native_draft"] is not True
            or request_profile(draft)["evidence"]["preview"]["promotion"] is not True
        ):
            message = "Selected task has no verified native promotion mechanics"
        elif (
            not is_video_operation(draft)
            or is_draft_promotion(draft["params"])
            or native_draft_findings(draft)
        ):
            message = (
                f"{draft['operation_id']} is not a 480p draft of this model"
                if draft["model"] in NATIVE_DRAFT_MODELS
                else f"{draft['operation_id']} is not a native preview matching verified controls"
            )
        elif execution_stage(request) == "promotion" and draft["model"] not in LEGACY_SEEDANCE_MODELS and (
            execution_stage(draft) != "native_draft" or not promotion_current(draft)
        ):
            message = "Native Draft source is missing its creation time or outside the promotion window"
        elif draft_input_findings(root, draft):
            message = "Selected Draft prompt, request hash or inherited references changed"
        elif not draft_selected(root, draft):
            message = f"{draft['operation_id']} has no approved review or selection"
        elif draft["prompt_sha256"] != request["prompt_sha256"]:
            message = f"Prompt differs from the prompt of {draft['operation_id']}"
        elif request["references"] and [
            (ref["sha256"], ref["role"], ref["binding"])
            for ref in request["references"]
        ] != [
            (ref["sha256"], ref["role"], ref["binding"]) for ref in draft["references"]
        ]:
            message = (
                f"References differ from {draft['operation_id']}; create a new "
                "native Draft to change creative inputs"
            )
        else:
            return []
    except (ValueError, OSError, UnicodeError, json.JSONDecodeError) as error:
        message = f"Cannot verify the draft: {error}"
    return [Finding("seedance.draft_promotion_source", message, "task_ids.json")]


def reference_findings(
    root: Path,
    references: list[dict[str, Any]],
    prompt: str,
    schema_version: int = 1,
    *,
    model: str = "",
    allow_board_references: bool = False,
    inherits_inputs: bool = False,
) -> list[Finding]:
    findings: list[Finding] = []
    guard_boards = board_guard_applies(model, allow_board_references)
    counters = {"Image": 0, "Video": 0, "Audio": 0}
    expected_bindings: list[str] = []
    for ref in references:
        path = ref["path"]
        board_flagged = guard_boards and is_board_artifact(path)
        if ref.get("control_only"):
            findings.append(
                Finding(
                    "references.control_only",
                    "Control-only assets are not eligible generation inputs",
                    path,
                )
            )
        try:
            target = contained_path(root, path)
        except ValueError as error:
            if board_flagged:
                findings.append(board_finding(path))
            findings.append(Finding("path.containment", str(error), path))
            continue
        if not board_flagged and guard_boards:
            board_flagged = is_board_artifact(
                target.relative_to(root.resolve()).as_posix()
            )
        if board_flagged:
            findings.append(board_finding(path))
        if file_sha256(target) != ref["sha256"]:
            findings.append(
                Finding("references.current_hashes", "Reference content changed", path)
            )
        if schema_version == 2:
            findings.extend(approval_decision_findings(root, ref, target))
        elif not approval_matches(root, ref, target):
            findings.append(
                Finding(
                    "approval.explicit_choice",
                    "Reference must match an explicit manifest selection",
                    path,
                )
            )
        media = (
            "Audio"
            if "audio" in ref["role"]
            else "Video"
            if "video" in ref["role"]
            else "Image"
        )
        counters[media] += 1
        expected = f"@{media} {counters[media]}"
        expected_bindings.append(ref["binding"])
        if ref["binding"] != expected or expected not in prompt:
            findings.append(
                Finding(
                    "references.ordered_bindings",
                    f"Expected bound input {expected}",
                    path,
                )
            )
    actual = set(re.findall(r"@(?:Image|Video|Audio) \d+\b", prompt))
    if inherits_inputs and not references:
        return findings
    if actual != set(expected_bindings):
        findings.append(
            Finding(
                "references.ordered_bindings",
                "Prompt bindings and ordered inputs differ",
            )
        )
    return findings


def local_schema_target(root: Any, reference: Any) -> Any:
    if not isinstance(reference, str):
        raise TypeError("Unsupported capability schema reference")
    if not reference.startswith("#"):
        raise ValueError("Capability schemas must be self-contained; remote references are not loaded")
    fragment = unquote(reference[1:], errors="strict")
    if not fragment:
        return root
    if not fragment.startswith("/"):
        raise ValueError("Unsupported capability schema reference; expected a local JSON pointer")
    target = root
    for token in fragment[1:].split("/"):
        if re.search(r"~(?:[^01]|$)", token):
            raise ValueError("Unsupported capability schema JSON pointer escape")
        key = token.replace("~1", "/").replace("~0", "~")
        if isinstance(target, dict) and key in target:
            target = target[key]
        elif (
            isinstance(target, list)
            and re.fullmatch(r"0|[1-9][0-9]*", key)
            and len(key) <= len(str(len(target)))
            and int(key) < len(target)
        ):
            target = target[int(key)]
        else:
            raise ValueError("Dangling capability schema JSON pointer")
    return target


def external_schema_references(value: Any) -> bool:
    pending = [(value, 0, False)]
    active: set[int] = set()
    targets: dict[int, Any] = {}
    count = 0
    while pending:
        schema, depth, leaving = pending.pop()
        if leaving:
            active.remove(id(schema))
            continue
        count += 1
        if depth > 64 or count > 4096:
            raise ValueError("Capability schema exceeds bounded traversal")
        if isinstance(schema, bool):
            continue
        if not isinstance(schema, dict):
            raise TypeError("Capability schema target must be an object or boolean")
        if id(schema) in active:
            raise ValueError("Capability schema has a recursive local target")
        active.add(id(schema))
        pending.append((schema, depth, True))
        if any(isinstance(schema.get(key), str) and not schema[key].startswith("#")
               for key in ("$ref", "$dynamicRef") if key in schema):
            return True
        for keyword in ("$ref", "$dynamicRef"):
            if keyword in schema:
                target = local_schema_target(value, schema[keyword])
                targets[id(target)] = target
                pending.append((target, depth + 1, False))
        for key in ("properties", "patternProperties", "$defs", "definitions",
                    "dependentSchemas"):
            children = schema.get(key)
            if isinstance(children, dict):
                pending.extend((child, depth + 1, False) for child in children.values())
        for key in ("allOf", "anyOf", "oneOf", "prefixItems"):
            children = schema.get(key)
            if isinstance(children, list):
                pending.extend((child, depth + 1, False) for child in children)
        for key in ("additionalProperties", "unevaluatedProperties", "propertyNames",
                    "items", "unevaluatedItems", "contains", "if", "then", "else", "not"):
            if key in schema:
                pending.append((schema[key], depth + 1, False))
    for target in targets.values():
        Draft202012Validator.check_schema(target)
    return False


def capability_findings(request: dict[str, Any], evidence: Any) -> list[Finding]:
    malformed = schema_findings(evidence, "capability-evidence.schema.json")
    if malformed:
        return [
            Finding("model.supported_mode", finding.message) for finding in malformed
        ]
    constraints = evidence.get("conditional_parameters", [])
    findings: list[Finding] = []
    if evidence.get("schema_version") == 2:
        findings.extend(profile_identity_findings(request, evidence))
    elif request_profile(request) is not None:
        findings.append(Finding("model.profile_binding", "Profile cannot use legacy evidence"))
    if evidence.get("model") != request["model"] or request[
        "operation"
    ] not in evidence.get("operations", []):
        findings.append(
            Finding(
                "model.supported_mode",
                "Model or operation is absent from capability evidence",
            )
        )
    properties = evidence.get("parameters", {})
    if not isinstance(properties, dict):
        return [
            Finding(
                "model.supported_mode", "Parameter evidence must be a schema mapping"
            )
        ]
    schema = {
        "type": "object",
        "properties": properties,
        "additionalProperties": False,
        "required": evidence.get("required_parameters", []),
    }
    if evidence.get("schema_version") == 2 and constraints:
        schema["allOf"] = constraints
    try:
        if external_schema_references(schema):
            return [Finding(
                "model.supported_mode",
                "Capability schemas must be self-contained; remote references are not loaded",
            )]
        Draft202012Validator.check_schema(schema)
        for error in Draft202012Validator(schema, registry=Registry()).iter_errors(request["params"]):
            message = error.message
            if request["model"] in NATIVE_DRAFT_MODELS:
                message += (
                    ". Resolve the Seedance 2.5 capability evidence or transport "
                    "without dropping native draft or falling back to plain 480p"
                )
            findings.append(Finding("model.supported_mode", message))
    except (SchemaError, TypeError, ValueError, Unresolvable) as error:
        findings.append(
            Finding("model.supported_mode", f"Invalid capability schema: {error}")
        )
    except RecursionError:
        findings.append(Finding("model.supported_mode", "Capability schema exceeds bounded recursion"))
    roles = [ref["role"] for ref in request["references"]]
    if any(role not in evidence.get("reference_roles", []) for role in roles):
        findings.append(
            Finding("model.supported_mode", "Reference role is unsupported")
        )
    maximum = evidence.get("max_references", 0)
    if not isinstance(maximum, int) or len(roles) > maximum:
        findings.append(
            Finding(
                "model.supported_mode", "Reference count exceeds verified allowance"
            )
        )
    if evidence.get("schema_version") == 2:
        for kind in ("image", "video", "audio"):
            count = sum(
                ("audio" if "audio" in role else "video" if "video" in role else "image") == kind
                for role in roles
            )
            limit = evidence["per_modality_limits"][kind]
            if count and (limit is None or count > limit):
                findings.append(Finding("model.supported_mode", f"{kind} allowance unknown or exceeded"))
    if (
        "reference_image" in roles
        and any(role in roles for role in ("first_frame", "last_frame"))
        and not evidence.get("supports_first_frame_with_reference_images", False)
    ):
        findings.append(
            Finding(
                "model.supported_mode",
                "Mixed frame and reference-image roles are not verified",
            )
        )
    return findings


def prepared_evidence_findings(
    project_root: Path,
    request: Any,
    allow_board_references: bool = False,
    *,
    existing_submission: bool = False,
) -> list[Finding]:
    findings = schema_findings(request, "generation-request.schema.json")
    if findings:
        return findings
    if existing_submission:
        findings.extend(persisted_profile_findings(request))
    else:
        if "provider_created_at" in request.get("extensions", {}):
            findings.append(Finding("submission.reconcile_unknown", "Fresh requests have no provider creation time"))
        findings.extend(native_draft_findings(request))
    root = Path(project_root).resolve()
    findings.extend(ordinary_final_findings(root, request))
    try:
        project_review_mode(root)
    except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
        findings.append(Finding("review.current_mode", str(error), "project.md"))
    try:
        prompt_path = contained_path(root, request["prompt_file"])
        prompt_bytes = prompt_path.read_bytes()
        prompt_text = prompt_bytes.decode("utf-8")
    except (ValueError, OSError, UnicodeError) as error:
        return [Finding("path.containment", str(error), request["prompt_file"])]
    if hashlib.sha256(prompt_bytes).hexdigest() != request["prompt_sha256"]:
        findings.append(
            Finding(
                "prompt.current_hash",
                "Prompt snapshot content changed",
                request["prompt_file"],
            )
        )
    try:
        digest = compute_request_hash(
            prompt_bytes,
            request["references"],
            request["model"],
            request["operation"],
            request["params"],
            approval_mode=request.get("approval_mode"),
            project_sha256=request.get("project_sha256"),
            capability_profile=request_profile(request),
            execution_stage=execution_stage(request),
        )
        if digest != request["request_sha256"]:
            findings.append(
                Finding(
                    "request.current_hash",
                    "Request content differs from the reviewed request",
                )
            )
    except (ValueError, TypeError) as error:
        findings.append(Finding("request.current_hash", str(error)))
    promotion = is_draft_promotion(request["params"])
    promotion_findings = draft_promotion_findings(root, request) if promotion else []
    findings.extend(
        reference_findings(
            root,
            request["references"],
            prompt_text,
            request["schema_version"],
            model=request["model"],
            allow_board_references=allow_board_references,
            inherits_inputs=promotion and not promotion_findings,
        )
    )
    findings.extend(promotion_findings)
    findings.extend(project_mode_findings(root, request))
    if (
        request["submission_status"] != "prepared"
        or request["provider_task_id"] is not None
    ):
        findings.append(
            Finding(
                "submission.reconcile_unknown",
                "Existing or uncertain operations must reconcile rather than submit",
            )
        )
    return findings


def validate_request(
    project_root: Path,
    request: Any,
    capability_evidence: Any,
    allow_board_references: bool = False,
    *,
    existing_submission: bool = False,
) -> list[Finding]:
    findings = prepared_evidence_findings(
        project_root,
        request,
        allow_board_references,
        existing_submission=existing_submission,
    )
    if schema_findings(request, "generation-request.schema.json"):
        return findings
    findings.extend(capability_findings(request, capability_evidence))
    return findings


def validate_review(
    review: Any, request_hash: str, required_rule_ids: list[str]
) -> list[Finding]:
    findings = schema_findings(review, "review-result.schema.json")
    if findings:
        return findings
    if (
        review["request_sha256"] != request_hash
        or review["reviewer_status"] != "complete"
    ):
        findings.append(
            Finding(
                "review.complete_evidence",
                "Review is incomplete or belongs to another request",
            )
        )
    seen: set[str] = set()
    for check in review["checks"]:
        if check["rule_id"] in seen:
            findings.append(
                Finding("review.complete_evidence", "Duplicate rule result")
            )
        seen.add(check["rule_id"])
        if check["status"] == "fail" or not check["evidence"].strip():
            findings.append(
                Finding(check["rule_id"], "Failed check or missing evidence")
            )
        if (
            check["status"] == "not_applicable"
            and check["rule_id"] in required_rule_ids
        ):
            findings.append(
                Finding(
                    check["rule_id"], "Required applicable checks cannot be skipped"
                )
            )
    for missing in set(required_rule_ids) - seen:
        findings.append(
            Finding("review.complete_evidence", f"Missing required rule: {missing}")
        )
    return findings


def request_review_findings(
    root: Path, review: Any, request_hash: str, required_rule_ids: list[str]
) -> list[Finding]:
    try:
        mode = project_review_mode(root)
    except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
        return [Finding("review.current_mode", str(error), "project.md")]
    if review is not None:
        return validate_review(review, request_hash, required_rule_ids)
    if mode == "strict" or required_rule_ids:
        return [
            Finding(
                "review.complete_evidence",
                "A completed review is required for strict mode or required rules",
            )
        ]
    return []


def reconcile_operation(
    operation: dict[str, Any], provider_observation: dict[str, Any]
) -> RecoveryDecision:
    task_id = operation.get("provider_task_id") or provider_observation.get(
        "provider_task_id"
    )
    status = provider_observation.get("provider_status")
    if status == "succeeded":
        return RecoveryDecision(
            "download", task_id, "Recover the existing output; do not regenerate"
        )
    if status in ("failed", "cancelled", "expired", "moderation_rejected"):
        return RecoveryDecision(
            "review_failure",
            task_id,
            "Review failure evidence before authorizing a new operation",
        )
    if task_id:
        return RecoveryDecision("poll", task_id, "Resume the existing provider task")
    return RecoveryDecision(
        "hold",
        None,
        "Acceptance is unknown; reconcile or obtain an explicit retry decision",
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only generation preflight; never calls a provider"
    )
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--capabilities", type=Path, required=True)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--required-rule", action="append", default=[])
    args = parser.parse_args()
    try:
        request = json.loads(args.request.read_text())
        findings = validate_request(
            args.project, request, json.loads(args.capabilities.read_text())
        )
        review = json.loads(args.review.read_text()) if args.review else None
        if args.review and review is None:
            findings.extend(schema_findings(review, "review-result.schema.json"))
        findings.extend(
            request_review_findings(
                args.project,
                review,
                request.get("request_sha256", "") if isinstance(request, dict) else "",
                args.required_rule,
            )
        )
    except (OSError, ValueError, TypeError, YAMLError) as error:
        findings = [Finding("input.readable", str(error))]
    print(
        json.dumps(
            {"ok": not findings, "findings": [asdict(f) for f in findings]}, indent=2
        )
    )
    return int(bool(findings))


if __name__ == "__main__":
    raise SystemExit(main())
