#!/usr/bin/env python3
"""Offline stdlib-only deterministic binary {0, 1} grader for sport-diving-code-001."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

DIVE_CODE_RE = re.compile(r"^(?:[1-4][01][1-9][A-C]|5[1-4][1-9][1-9][A-D]|6[1-4][1-9](?:[1-9])?[A-D])$")


class StrictJSONError(ValueError):
    """Raised on duplicate keys, whitespace-padded/colliding keys, or non-finite constants."""


def _strict_object_pairs_hook(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    obj: dict[str, Any] = {}
    seen_stripped: set[str] = set()
    for key, val in pairs:
        if not isinstance(key, str):
            raise StrictJSONError("Non-string JSON key")
        stripped = key.strip()
        if key != stripped:
            raise StrictJSONError(f"Key has leading/trailing whitespace: {key!r}")
        if key in obj or stripped in seen_stripped:
            raise StrictJSONError(f"Duplicate or colliding JSON key: {key!r}")
        seen_stripped.add(stripped)
        obj[key] = val
    return obj


def _reject_non_finite(token: str) -> Any:
    raise StrictJSONError(f"Disallowed non-finite JSON constant: {token!r}")


def load_strict_json(path: Path) -> Any:
    raw = path.read_bytes().decode("utf-8")
    if not raw.strip():
        raise StrictJSONError("Empty JSON file")
    return json.loads(
        raw,
        object_pairs_hook=_strict_object_pairs_hook,
        parse_constant=_reject_non_finite,
    )


def grade(pred_path: Path, gt_path: Path) -> tuple[int, dict[str, Any]]:
    report: dict[str, Any] = {
        "task_id": "sport-diving-code-001",
        "score": 0,
        "correct": 0,
        "total": 0,
        "error": None,
        "per_clip": {},
    }

    try:
        gt_data = load_strict_json(gt_path)
        if not isinstance(gt_data, dict) or not isinstance(gt_data.get("answers"), dict):
            raise ValueError("GT JSON must contain an 'answers' object")
        expected: dict[str, str] = gt_data["answers"]
        expected_keys = set(expected.keys())
        report["total"] = len(expected_keys)
    except Exception as exc:
        report["error"] = f"Failed to load ground truth: {exc}"
        return 0, report

    if not pred_path.is_file():
        report["error"] = f"Prediction file not found: {pred_path}"
        return 0, report

    try:
        submitted = load_strict_json(pred_path)
    except Exception as exc:
        report["error"] = f"Invalid prediction JSON: {exc}"
        return 0, report

    if not isinstance(submitted, dict):
        report["error"] = "Top-level JSON value must be an object"
        return 0, report

    if set(submitted.keys()) != {"clips"}:
        report["error"] = (
            f"Top-level keys must be exactly {{'clips'}}, got {sorted(submitted.keys())}"
        )
        return 0, report

    clips = submitted["clips"]
    if not isinstance(clips, dict):
        report["error"] = "'clips' must be a JSON object"
        return 0, report

    sub_keys = set(clips.keys())
    if sub_keys != expected_keys:
        missing = sorted(expected_keys - sub_keys)
        extra = sorted(sub_keys - expected_keys)
        report["error"] = f"Key mismatch in 'clips': missing={missing}, extra={extra}"
        return 0, report

    correct = 0
    invalid_entries: list[str] = []
    for key in sorted(expected_keys):
        val = clips[key]
        if not isinstance(val, str):
            invalid_entries.append(f"{key}: expected str, got {type(val).__name__}")
            report["per_clip"][key] = {"predicted": None, "valid_format": False, "match": False}
            continue
        if val != val.strip() or not DIVE_CODE_RE.match(val):
            invalid_entries.append(f"{key}: invalid FINA dive code format {val!r}")
            report["per_clip"][key] = {"predicted": val, "valid_format": False, "match": False}
            continue
        is_match = val == expected[key]
        if is_match:
            correct += 1
        report["per_clip"][key] = {
            "predicted": val,
            "valid_format": True,
            "match": is_match,
        }

    report["correct"] = correct
    if invalid_entries:
        report["error"] = "; ".join(invalid_entries)
        report["score"] = 0
        return 0, report

    score = 1 if correct == len(expected_keys) else 0
    report["score"] = score
    return score, report


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    default_ws = Path(os.environ.get("VLE_WORKSPACE_DIR", "/workspace"))

    parser = argparse.ArgumentParser(
        description="Deterministic binary {0, 1} grader for sport-diving-code-001."
    )
    parser.add_argument(
        "--gt",
        type=Path,
        default=script_dir / "gt.json",
        help="Path to gt.json",
    )
    parser.add_argument(
        "--pred",
        type=Path,
        default=default_ws / "answer.json",
        help="Path to predicted answer.json",
    )
    parser.add_argument(
        "--reward",
        type=Path,
        default=None,
        help="Optional output path for plain-text binary score (0 or 1)",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=None,
        help="Optional output path for detailed JSON diagnostic report",
    )
    args = parser.parse_args()

    try:
        score, report = grade(args.pred, args.gt)
    except Exception as exc:
        score = 0
        report = {
            "task_id": "sport-diving-code-001",
            "score": 0,
            "correct": 0,
            "total": 10,
            "error": f"Internal grading error: {exc}",
            "per_clip": {},
        }

    if args.reward is not None:
        args.reward.parent.mkdir(parents=True, exist_ok=True)
        args.reward.write_text(f"{1 if score == 1 else 0}\n", encoding="utf-8")

    if args.report is not None:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
