#!/usr/bin/env python3
"""Offline stdlib-only deterministic binary {0, 1} grader for sport-skateboard-trick-001.

Matches workspace/instruction.md verbatim:
- Strict JSON validation: rejects missing/empty/non-UTF-8 files, duplicate keys,
  whitespace-padded or whitespace-colliding keys, and NaN/Infinity constants.
- Exact top-level schema {"clips": {"clip_01": "<label>", ..., "clip_10": "<label>"}}.
- Exact key-set match (no missing or extra keys) and exact lowercase label membership.
- Strict binary all-correct scoring: 10/10 exact match -> 1, otherwise -> 0.
- Crash-free malformed handling: always writes reward 0 and exits 0 on any error.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

TASK_ID = "sport-skateboard-trick-001"
VALID_LABELS = frozenset(
    {
        "kickflip",
        "heelflip",
        "varial_kickflip",
        "hardflip",
        "inward_heelflip",
        "360_flip",
    }
)


class StrictJSONError(ValueError):
    """Raised on duplicate keys, whitespace-padded/colliding keys, or invalid constants."""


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


def _reject_constant(token: str) -> Any:
    raise StrictJSONError(f"Forbidden JSON constant: {token!r}")


def load_strict_json(path: Path) -> Any:
    raw = path.read_bytes().decode("utf-8")
    if not raw.strip():
        raise StrictJSONError("Empty JSON file")
    return json.loads(
        raw,
        object_pairs_hook=_strict_object_pairs_hook,
        parse_constant=_reject_constant,
    )


def grade(pred_path: Path, gt_path: Path) -> tuple[int, dict[str, Any]]:
    report: dict[str, Any] = {
        "task_id": TASK_ID,
        "reward": 0,
        "exact_match": False,
        "correct": 0,
        "total": 0,
        "error": None,
        "per_clip": {},
    }

    try:
        gt_data = load_strict_json(gt_path)
        if not isinstance(gt_data, dict) or not isinstance(gt_data.get("answers"), dict):
            report["error"] = "Ground truth JSON missing valid 'answers' object"
            return 0, report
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
        report["error"] = f"Top-level JSON value must be an object, got {type(submitted).__name__}"
        return 0, report

    if set(submitted.keys()) != {"clips"}:
        report["error"] = (
            f"Top-level keys must be exactly {{'clips'}}, got {sorted(submitted.keys())}"
        )
        return 0, report

    clips = submitted["clips"]
    if not isinstance(clips, dict):
        report["error"] = f"'clips' must be a JSON object, got {type(clips).__name__}"
        return 0, report

    sub_keys = set(clips.keys())
    if sub_keys != expected_keys:
        missing = sorted(expected_keys - sub_keys)
        extra = sorted(sub_keys - expected_keys)
        report["error"] = f"Clip key mismatch: missing={missing}, extra={extra}"
        return 0, report

    correct = 0
    for key in sorted(expected_keys):
        val = clips[key]
        if not isinstance(val, str):
            report["error"] = f"Invalid value type for {key!r}: expected str, got {type(val).__name__}"
            return 0, report
        if val not in VALID_LABELS:
            report["error"] = (
                f"Invalid label for {key!r}: {val!r} not in {sorted(VALID_LABELS)}"
            )
            return 0, report
        is_match = val == expected[key]
        if is_match:
            correct += 1
        report["per_clip"][key] = {
            "predicted": val,
            "match": is_match,
        }

    reward = 1 if correct == len(expected_keys) and len(expected_keys) > 0 else 0
    report["correct"] = correct
    report["exact_match"] = reward == 1
    report["reward"] = reward
    return reward, report


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    default_ws = Path(os.environ.get("VLE_WORKSPACE_DIR", "/workspace"))
    default_log_dir = os.environ.get("VLE_LOG_DIR", "")

    parser = argparse.ArgumentParser(
        description=f"Deterministic binary {{0, 1}} grader for {TASK_ID}"
    )
    parser.add_argument(
        "--gt",
        type=Path,
        default=script_dir / "gt.json",
        help="Path to ground-truth gt.json",
    )
    parser.add_argument(
        "--pred",
        "--answer",
        dest="pred",
        type=Path,
        default=default_ws / "answer.json",
        help="Path to submitted prediction JSON (default: /workspace/answer.json)",
    )
    parser.add_argument(
        "--reward",
        type=Path,
        default=None,
        help="Optional output file path for binary reward text (0 or 1)",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=None,
        help="Optional output file path for JSON grading report",
    )
    args = parser.parse_args()

    try:
        reward, report = grade(args.pred, args.gt)
    except Exception as exc:
        reward = 0
        report = {
            "task_id": TASK_ID,
            "reward": 0,
            "exact_match": False,
            "correct": 0,
            "total": 0,
            "error": f"Unhandled evaluation error: {exc}",
            "per_clip": {},
        }

    reward_int = 1 if reward == 1 else 0
    report["reward"] = reward_int

    reward_path = args.reward
    report_path = args.report
    if default_log_dir and reward_path is None:
        reward_path = Path(default_log_dir) / "reward.txt"
    if default_log_dir and report_path is None:
        report_path = Path(default_log_dir) / "report.json"

    try:
        if reward_path is not None:
            reward_path.parent.mkdir(parents=True, exist_ok=True)
            reward_path.write_text(f"{reward_int}\n", encoding="utf-8")
        if report_path is not None:
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(
                json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
    except Exception as exc:
        report["io_warning"] = str(exc)

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
