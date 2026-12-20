"""Reviewed Seedance limits, independent of the request's capability evidence."""

import json
from pathlib import Path
from typing import Any

CONSTRAINTS = Path(__file__).resolve().parents[1] / "contracts/seedance-constraints.json"
VIDEO_VERBS = frozenset({
    "generate", "edit", "extend", "generate_variations",
    "text_to_video", "image_to_video", "first_last_frame_to_video", "reference_to_video",
})


def _read_constraints() -> dict[str, Any]:
    document = json.loads(CONSTRAINTS.read_text(encoding="utf-8"))
    if not isinstance(document, dict) or document.get("schema_version") != 1:
        raise ValueError("Unknown constraint format")
    models = document.get("models")
    if not isinstance(models, dict) or not models:
        raise ValueError("Missing model restrictions")
    for name, rule in models.items():
        if (
            not name or name != name.strip().lower()
            or not isinstance(rule, dict)
            or type(rule.get("native_draft")) is not bool
            or type(rule.get("promotion")) is not bool
            or type(rule.get("provisional")) is not bool
            or (rule["promotion"] and not rule["native_draft"])
            or not isinstance(rule.get("resolutions"), list)
            or not rule["resolutions"]
            or not all(isinstance(v, str) and v for v in rule["resolutions"])
        ):
            raise ValueError("Invalid model restrictions")
    return models


def constraint_error(
    model: str,
    operation: str,
    params: dict[str, Any],
    evidence: dict[str, Any],
    *,
    native: bool,
    promotion: bool,
) -> str | None:
    """Apply ceilings to fresh Seedance operations. A match never grants access."""
    if operation not in VIDEO_VERBS:
        return "Select a supported Seedance video operation, separate from the provider tool name"
    if evidence.get("schema_version") != 2 or evidence.get("support") != "verified":
        return "Fresh Seedance requests need verified version 2 operation support"
    access = evidence.get("access")
    if "access" in evidence and (
        not isinstance(access, dict)
        or access.get("status") != "verified"
        or access.get("project_scoped") is not True
        or not isinstance(access.get("source"), str)
        or not access["source"].strip()
    ):
        return "Supplied project access evidence is incomplete or unresolved for this route"
    try:
        rule = _read_constraints().get(model.strip().lower())
    except (OSError, ValueError):
        return "Cannot verify the repository's Seedance restrictions"
    if rule is None:
        return None
    if not rule["native_draft"] and (native or "draft" in params):
        return "Native Draft is unavailable for this exact model. Omit Draft controls."
    if not rule["promotion"] and (promotion or "draft_task_id" in params):
        return "Task-ID promotion is unavailable for this exact model"
    if "resolution" in params and params["resolution"] not in rule["resolutions"]:
        return "Resolution is outside the reviewed output choices for this exact model"
    if rule["provisional"] and access is None:
        return "Provisional model needs current project access evidence for this operation and route"
    return None
