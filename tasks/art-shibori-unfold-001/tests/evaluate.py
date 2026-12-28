#!/usr/bin/env python3
"""Offline stdlib-only deterministic binary {0, 1} verifier for art-shibori-unfold-001.

Enforces Vision's Last Exam (VLE) verifier standards:
- Exact top-level keyset {"matches"} and exact clip keyset from ground truth
- Strict 1-to-1 bijection over the valid swatch set (rejects duplicate swatch mappings)
- Strict JSON key uniqueness (rejects duplicate, whitespace-padded, or colliding keys)
- Rejects NaN / Infinity / -Infinity constants, null, non-string, or whitespace-padded values
- Crash-free malformed handling: missing, empty, invalid UTF-8, or malformed inputs always
  exit 0 and assign binary reward 0.
"""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path
from typing import Any

TASK_ID = "art-shibori-unfold-001"
DEFAULT_GT_PATH = Path(__file__).resolve().parent / "gt.json"
DEFAULT_VERIFIER_DIR = Path("/logs/verifier")


class StrictJSONError(ValueError):
    """Raised on duplicate, whitespace-padded, or colliding keys, or disallowed constants."""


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


def grade(pred_path: Path, gt_path: Path) -> tuple[int, dict[str, Any]]:
    report: dict[str, Any] = {
        "task_id": TASK_ID,
        "reward": 0,
        "exact_match": False,
        "is_bijection": False,
        "correct": 0,
        "total": 0,
        "accuracy": 0.0,
        "error": None,
        "per_clip": {},
    }

    try:
        gt_data = load_strict_json(gt_path)
        if not isinstance(gt_data, dict) or not isinstance(gt_data.get("matches"), dict):
            report["error"] = "Malformed ground-truth JSON: missing 'matches' object"
            return 0, report
        expected_raw = gt_data["matches"]
        if not expected_raw or not all(
            isinstance(k, str) and isinstance(v, str) and k == k.strip() and v == v.strip()
            for k, v in expected_raw.items()
        ):
            report["error"] = "Malformed ground-truth 'matches' entries"
            return 0, report
        expected: dict[str, str] = expected_raw
        expected_keys = set(expected.keys())
        valid_swatches = set(expected.values())
        if len(valid_swatches) != len(expected_keys):
            report["error"] = "Malformed ground-truth: 'matches' is not a bijection"
            return 0, report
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

    if set(submitted.keys()) != {"matches"}:
        report["error"] = (
            f"Top-level keys must be exactly ['matches'], got {sorted(submitted.keys())}"
        )
        return 0, report

    matches = submitted["matches"]
    if not isinstance(matches, dict):
        report["error"] = f"'matches' must be a JSON object, got {type(matches).__name__}"
        return 0, report

    sub_keys = set(matches.keys())
    if sub_keys != expected_keys:
        missing = sorted(expected_keys - sub_keys)
        extra = sorted(sub_keys - expected_keys)
        report["error"] = f"Key mismatch in 'matches': missing={missing}, extra={extra}"
        return 0, report

    predicted_vals: list[str] = []
    for key in sorted(expected_keys):
        val = matches[key]
        if not isinstance(val, str):
            report["error"] = f"Non-string value for {key!r}: got {type(val).__name__}"
            return 0, report
        if val != val.strip():
            report["error"] = f"Whitespace-padded swatch ID for {key!r}: {val!r}"
            return 0, report
        if val not in valid_swatches:
            report["error"] = (
                f"Invalid swatch ID for {key!r}: got {val!r}, "
                f"expected one of {sorted(valid_swatches)}"
            )
            return 0, report
        predicted_vals.append(val)

    counts = Counter(predicted_vals)
    duplicates = sorted(s for s, c in counts.items() if c > 1)
    if duplicates:
        report["error"] = f"Duplicate swatch assignments (not a 1-to-1 bijection): {duplicates}"
        return 0, report

    report["is_bijection"] = True

    correct = 0
    for key in sorted(expected_keys):
        val = matches[key]
        is_match = val == expected[key]
        if is_match:
            correct += 1
        report["per_clip"][key] = {
            "predicted": val,
            "match": is_match,
        }

    reward = 1 if correct == len(expected_keys) else 0
    report["correct"] = correct
    report["accuracy"] = correct / len(expected_keys)
    report["exact_match"] = reward == 1
    report["reward"] = reward
    return reward, report


def _write_text_safe(path: Path, text: str) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except Exception:
        pass


def main(argv: list[str] | None = None) -> int:
    default_ws = Path(os.environ.get("VLE_WORKSPACE_DIR", "/workspace"))
    default_log = Path(os.environ.get("VLE_LOG_DIR", str(DEFAULT_VERIFIER_DIR)))

    parser = argparse.ArgumentParser(
        description=f"Deterministic binary bijection grader for {TASK_ID}"
    )
    parser.add_argument(
        "--gt",
        type=Path,
        default=DEFAULT_GT_PATH,
        help="Path to ground-truth gt.json",
    )
    parser.add_argument(
        "--pred",
        "--answer",
        dest="pred",
        type=Path,
        default=default_ws / "answer.json",
        help="Path to submitted answer.json",
    )
    parser.add_argument(
        "--reward",
        "--reward-path",
        dest="reward",
        type=Path,
        default=None,
        help="Optional path to write binary reward text file (0 or 1)",
    )
    parser.add_argument(
        "--report",
        "--report-path",
        dest="report",
        type=Path,
        default=None,
        help="Optional path to write structured evaluation report JSON",
    )
    args = parser.parse_args(argv)

    try:
        reward, report = grade(args.pred, args.gt)
    except Exception as exc:
        reward = 0
        report = {
            "task_id": TASK_ID,
            "reward": 0,
            "exact_match": False,
            "is_bijection": False,
            "correct": 0,
            "total": 0,
            "accuracy": 0.0,
            "error": f"Unhandled evaluator error: {exc}",
            "per_clip": {},
        }

    reward_int = 1 if reward == 1 else 0
    report["reward"] = reward_int

    out_reward = args.reward
    if out_reward is None and default_log.exists():
        out_reward = default_log / "reward.txt"
    if out_reward is not None:
        _write_text_safe(out_reward, f"{reward_int}\n")

    if args.report is not None:
        _write_text_safe(
            args.report, json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        )

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
