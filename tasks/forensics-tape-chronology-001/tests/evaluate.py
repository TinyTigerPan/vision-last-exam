#!/usr/bin/env python3
"""Offline stdlib-only deterministic binary {0, 1} grader for forensics-tape-chronology-001.

Enforces Vision's Last Exam (VLE) verifier standards:
- Supports --gt, --pred, --reward, and --report CLI flags.
- Strict JSON parsing: rejects duplicate keys, whitespace-padded keys, keys colliding
  after whitespace stripping, and NaN / Infinity / -Infinity constants.
- Exact top-level schema {"cases": {...}} and exact case keyset {"case_01" .. "case_06"}.
- Per-case strict permutation validation: exact list of uppercase single-letter strings
  matching each case's expected label set, with no duplicates or whitespace padding.
- Strict binary all-or-nothing scoring: reward is 1 iff all 6 cases match ground truth, else 0.
- Crash-free malformed handling: missing, empty, invalid UTF-8, or malformed inputs always
  exit 0 and assign binary reward 0.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

TASK_ID = "forensics-tape-chronology-001"
DEFAULT_PRED_PATH = Path("/workspace/answer.json")
DEFAULT_GT_PATH = Path(__file__).resolve().parent / "gt.json"
DEFAULT_REWARD_PATH = Path("/logs/verifier/reward.txt")


class StrictJSONError(ValueError):
    """Raised on duplicate, whitespace-padded, or colliding keys, or disallowed constants."""


def _strict_object_pairs_hook(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    seen_stripped: set[str] = set()
    for key, val in pairs:
        if not isinstance(key, str):
            raise StrictJSONError("Non-string JSON key")
        stripped = key.strip()
        if key != stripped:
            raise StrictJSONError(f"Whitespace-padded JSON key: {key!r}")
        if key in out or stripped in seen_stripped:
            raise StrictJSONError(f"Duplicate or colliding JSON key: {key!r}")
        seen_stripped.add(stripped)
        out[key] = val
    return out


def _reject_constant(token: str) -> Any:
    raise StrictJSONError(f"Disallowed JSON constant: {token!r}")


def load_strict_json(path: Path) -> Any:
    if not path.is_file():
        raise StrictJSONError(f"File not found: {path}")
    raw = path.read_bytes().decode("utf-8")
    if not raw.strip():
        raise StrictJSONError("Empty JSON file")
    return json.loads(
        raw,
        object_pairs_hook=_strict_object_pairs_hook,
        parse_constant=_reject_constant,
    )


def validate_permutation(value: Any, expected_labels: set[str], case_id: str) -> list[str]:
    if not isinstance(value, list):
        raise StrictJSONError(f"{case_id}: expected JSON array, got {type(value).__name__}")
    if len(value) != len(expected_labels):
        raise StrictJSONError(
            f"{case_id}: expected length {len(expected_labels)}, got {len(value)}"
        )
    seen: set[str] = set()
    out: list[str] = []
    for idx, item in enumerate(value):
        if not isinstance(item, str):
            raise StrictJSONError(
                f"{case_id}[{idx}]: expected string label, got {type(item).__name__}"
            )
        if item != item.strip():
            raise StrictJSONError(f"{case_id}[{idx}]: whitespace-padded label {item!r}")
        if item not in expected_labels:
            raise StrictJSONError(
                f"{case_id}[{idx}]: invalid label {item!r} (expected one of {sorted(expected_labels)})"
            )
        if item in seen:
            raise StrictJSONError(f"{case_id}[{idx}]: duplicate label {item!r}")
        seen.add(item)
        out.append(item)
    return out


def grade(gt_path: Path, pred_path: Path) -> tuple[int, dict[str, Any]]:
    report: dict[str, Any] = {
        "task_id": TASK_ID,
        "reward": 0,
        "valid_schema": False,
        "exact_matches": 0,
        "total_cases": 0,
        "per_case": {},
        "error": None,
    }
    try:
        gt_obj = load_strict_json(gt_path)
        if not isinstance(gt_obj, dict) or "cases" not in gt_obj or not isinstance(gt_obj["cases"], dict):
            raise StrictJSONError("Invalid ground-truth JSON structure")
        gt_cases: dict[str, list[str]] = gt_obj["cases"]
        expected_case_keys = set(gt_cases.keys())
        report["total_cases"] = len(expected_case_keys)

        pred_obj = load_strict_json(pred_path)
        if not isinstance(pred_obj, dict):
            raise StrictJSONError(f"Top-level JSON must be an object, got {type(pred_obj).__name__}")
        if set(pred_obj.keys()) != {"cases"}:
            raise StrictJSONError(
                f"Top-level keys must be exactly {{'cases'}}, got {sorted(pred_obj.keys())}"
            )
        pred_cases = pred_obj["cases"]
        if not isinstance(pred_cases, dict):
            raise StrictJSONError(f"'cases' must be a JSON object, got {type(pred_cases).__name__}")
        if set(pred_cases.keys()) != expected_case_keys:
            missing = sorted(expected_case_keys - set(pred_cases.keys()))
            extra = sorted(set(pred_cases.keys()) - expected_case_keys)
            raise StrictJSONError(f"Case keyset mismatch (missing={missing}, extra={extra})")

        exact_matches = 0
        for cid in sorted(expected_case_keys):
            gt_seq = gt_cases[cid]
            expected_labels = set(gt_seq)
            pred_seq = validate_permutation(pred_cases[cid], expected_labels, cid)
            matched = pred_seq == gt_seq
            if matched:
                exact_matches += 1
            report["per_case"][cid] = {
                "matched": matched,
                "pred": pred_seq,
                "expected_length": len(gt_seq),
            }

        report["valid_schema"] = True
        report["exact_matches"] = exact_matches
        reward = 1 if exact_matches == len(expected_case_keys) else 0
        report["reward"] = reward
        return reward, report
    except Exception as exc:
        report["error"] = f"{type(exc).__name__}: {exc}"
        report["reward"] = 0
        return 0, report


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Binary grader for {TASK_ID}")
    parser.add_argument("--gt", type=Path, default=DEFAULT_GT_PATH, help="Path to gt.json")
    parser.add_argument("--pred", type=Path, default=DEFAULT_PRED_PATH, help="Path to answer.json")
    parser.add_argument("--reward", type=Path, default=None, help="Optional path to write binary reward (0 or 1)")
    parser.add_argument("--report", type=Path, default=None, help="Optional path to write JSON evaluation report")
    args = parser.parse_args()

    reward, report = grade(args.gt, args.pred)

    if args.reward is not None:
        try:
            args.reward.parent.mkdir(parents=True, exist_ok=True)
            args.reward.write_text(f"{reward}\n", encoding="utf-8")
        except Exception:
            pass
    elif DEFAULT_REWARD_PATH.parent.is_dir():
        try:
            DEFAULT_REWARD_PATH.write_text(f"{reward}\n", encoding="utf-8")
        except Exception:
            pass

    if args.report is not None:
        try:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        except Exception:
            pass

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
