#!/usr/bin/env python3
"""Offline deterministic binary {0, 1} verifier for phys-tuningfork-splash-001.

Enforces Vision's Last Exam (VLE) verifier standards:
- Exact top-level key-set completeness (only 'ascending_order', no extra keys)
- Strict JSON key uniqueness (rejects duplicate, whitespace-padded, or colliding keys)
- Rejects NaN / Infinity / -Infinity constants and non-integer / boolean / invalid entries
- Strict permutation of 1..8 matching exact ground-truth chronological order
- Crash-free malformed handling: always exits 0 and writes reward=0 on any invalid submission
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

TASK_ID = "phys-tuningfork-splash-001"
VALID_IDS = frozenset(range(1, 9))


class StrictJSONError(ValueError):
    """Raised on duplicate, whitespace-padded, or colliding keys, or invalid constants."""


def _strict_pairs_hook(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    stripped_seen: set[str] = set()
    for key, val in pairs:
        if not isinstance(key, str):
            raise StrictJSONError("Non-string JSON key")
        stripped = key.strip()
        if key != stripped:
            raise StrictJSONError(f"JSON key has leading/trailing whitespace: {key!r}")
        if key in out or stripped in stripped_seen:
            raise StrictJSONError(f"Duplicate or whitespace-colliding JSON key: {key!r}")
        stripped_seen.add(stripped)
        out[key] = val
    return out


def _reject_constant(token: str) -> Any:
    raise StrictJSONError(f"Disallowed JSON constant: {token!r}")


def load_strict_json(path: Path) -> Any:
    raw = path.read_bytes().decode("utf-8")
    if not raw.strip():
        raise StrictJSONError("Empty JSON file")
    return json.loads(
        raw,
        object_pairs_hook=_strict_pairs_hook,
        parse_constant=_reject_constant,
    )


def kendall_fraction(pred: list[int], expected: list[int]) -> float:
    pos = {value: idx for idx, value in enumerate(pred)}
    concordant = sum(
        1
        for i in range(len(expected))
        for j in range(i + 1, len(expected))
        if pos[expected[i]] < pos[expected[j]]
    )
    total_pairs = len(expected) * (len(expected) - 1) // 2
    return concordant / total_pairs


def adjacent_matches(pred: list[int], expected: list[int]) -> int:
    exp_edges = {(expected[i], expected[i + 1]) for i in range(len(expected) - 1)}
    pred_edges = {(pred[i], pred[i + 1]) for i in range(len(pred) - 1)}
    return len(exp_edges & pred_edges)


def grade(pred_path: Path, gt_path: Path) -> tuple[int, dict[str, Any]]:
    report: dict[str, Any] = {
        "task_id": TASK_ID,
        "reward": 0,
        "valid_permutation": False,
        "continuous_kendall_fraction": 0.0,
        "adjacent_transitions_correct": 0,
        "error": None,
        "pred": None,
        "expected": None,
    }

    try:
        gt = load_strict_json(gt_path)
        expected = gt["ascending_order"]
        if (
            not isinstance(expected, list)
            or len(expected) != 8
            or any(isinstance(v, bool) or not isinstance(v, int) for v in expected)
            or set(expected) != VALID_IDS
        ):
            report["error"] = "Malformed ground-truth ascending_order"
            return 0, report
        report["expected"] = expected
    except Exception as exc:
        report["error"] = f"Failed to load ground truth: {exc}"
        return 0, report

    if not pred_path.is_file():
        report["error"] = f"Answer file not found: {pred_path}"
        return 0, report

    try:
        payload = load_strict_json(pred_path)
    except Exception as exc:
        report["error"] = f"Invalid answer JSON: {exc}"
        return 0, report

    if not isinstance(payload, dict):
        report["error"] = "Top-level JSON value must be an object"
        return 0, report

    if set(payload.keys()) != {"ascending_order"}:
        report["error"] = (
            f"Top-level keys must be exactly ['ascending_order'], got {sorted(payload.keys())}"
        )
        return 0, report

    raw = payload["ascending_order"]
    if not isinstance(raw, list) or len(raw) != 8:
        report["error"] = "ascending_order must be a list of length 8"
        return 0, report

    if any(isinstance(value, bool) or not isinstance(value, int) for value in raw):
        report["error"] = "All entries in ascending_order must be integers"
        return 0, report

    pred = list(raw)
    report["pred"] = pred

    valid_permutation = len(pred) == 8 and set(pred) == VALID_IDS
    report["valid_permutation"] = valid_permutation
    if not valid_permutation:
        report["error"] = "ascending_order must be a permutation of 1..8"
        return 0, report

    reward = 1 if pred == expected else 0
    report["reward"] = reward
    report["continuous_kendall_fraction"] = round(kendall_fraction(pred, expected), 4)
    report["adjacent_transitions_correct"] = adjacent_matches(pred, expected)
    return reward, report


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    default_ws = Path(os.environ.get("VLE_WORKSPACE_DIR", "/workspace"))
    default_log = Path(os.environ.get("VLE_LOG_DIR", "/logs/verifier"))

    ap = argparse.ArgumentParser(description=f"Grade {TASK_ID} submission.")
    ap.add_argument("--gt", type=Path, default=script_dir / "gt.json")
    ap.add_argument("--pred", type=Path, default=default_ws / "answer.json")
    ap.add_argument("--reward", type=Path, default=default_log / "reward.txt")
    ap.add_argument("--report", type=Path, default=default_log / "report.json")
    args = ap.parse_args()

    try:
        reward, report = grade(args.pred, args.gt)
    except Exception as exc:
        reward = 0
        report = {
            "task_id": TASK_ID,
            "reward": 0,
            "valid_permutation": False,
            "continuous_kendall_fraction": 0.0,
            "adjacent_transitions_correct": 0,
            "error": f"Unexpected verifier error: {exc}",
            "pred": None,
            "expected": None,
        }

    try:
        args.reward.parent.mkdir(parents=True, exist_ok=True)
        args.reward.write_text(f"{reward}\n", encoding="utf-8")
    except Exception:
        pass

    try:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    except Exception:
        pass

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
