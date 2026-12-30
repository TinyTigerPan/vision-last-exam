#!/usr/bin/env python3
"""Offline stdlib verifier for forensics-overlapped-latent-001."""
import argparse, json, os
from collections import Counter
from pathlib import Path

TID = "forensics-overlapped-latent-001"
DEF_GT = Path(__file__).resolve().parent / "gt.json"


class SErr(ValueError): pass
def _surr(s): return any(0xD800 <= ord(c) <= 0xDFFF for c in s)
def _bad_c(tok): raise SErr(tok)
def _p_int(tok):
    if len(tok) > 100: raise SErr("Int")
    return int(tok)


def _pairs(ps):
    out = {}
    for k, v in ps:
        if type(k) is not str or not k or _surr(k) or k != k.strip() or k in out: raise SErr("Key")
        out[k] = v
    return out


def _chk(x):
    t = type(x)
    if t is str:
        if _surr(x): raise SErr("Surr")
    elif t is dict:
        for k, v in x.items(): _chk(k); _chk(v)
    elif t is list:
        for v in x: _chk(v)


def load_strict(p):
    if not p.is_file(): raise SErr("Missing")
    sz = p.stat().st_size
    if sz == 0 or sz > 1_048_576: raise SErr(f"Size {sz}")
    b = p.read_bytes()
    if b.startswith(b"\xef\xbb\xbf"): raise SErr("BOM")
    raw = b.decode("utf-8", errors="strict")
    if not raw.strip() or _surr(raw): raise SErr("Raw")
    obj = json.loads(raw, object_pairs_hook=_pairs, parse_constant=_bad_c, parse_int=_p_int)
    _chk(obj)
    return obj


def _ok_s(x): return type(x) is str and bool(x) and x == x.strip() and not _surr(x)
def _ok_p(v, okv): return type(v) is list and len(v) == 2 and all(_ok_s(x) and x in okv for x in v)


def _err(msg, n=0):
    return 0, {"task_id": TID, "reward": 0, "exact_match": False, "correct": 0, "total": n,
               "accuracy": 0.0, "component_hits": 0, "component_total": 2 * n, "error": msg, "per_case": {}}


def grade(pred_p, gt_p):
    try:
        gt = load_strict(gt_p)
        exp = gt.get("matches") if type(gt) is dict else None
        refs = gt.get("valid_references") if type(gt) is dict else None
        if not (type(refs) is list and refs and all(_ok_s(r) for r in refs)): return _err("Bad gt")
        okv = set(refs)
        if len(okv) != len(refs) or not (type(exp) is dict and exp and all(_ok_s(k) and _ok_p(v, okv) for k, v in exp.items())):
            return _err("Bad gt")
        keys = set(exp)
    except Exception as e:
        return _err(f"GT err: {e}")

    n = len(keys)
    try: sub = load_strict(pred_p)
    except Exception as e: return _err(f"Bad JSON: {e}", n)

    if type(sub) is not dict or set(sub) != {"matches"} or type(sub["matches"]) is not dict:
        return _err("Root must have only 'matches'", n)
    pm = sub["matches"]
    if set(pm) != keys: return _err(f"Keys mismatch: {sorted(keys ^ set(pm))}", n)

    pc, ok_n, ch = {}, 0, 0
    for k in sorted(keys):
        pv, ev = pm[k], exp[k]
        if not _ok_p(pv, okv): return _err(f"Bad pair: {k}", n)
        ps, es = sorted(pv), sorted(ev)
        ok = ps == es
        ok_n += int(ok)
        hits = sum((Counter(ps) & Counter(es)).values())
        ch += hits
        pc[k] = {"predicted": ps, "exact_match": ok, "component_hits": hits}

    rew = int(ok_n == n)
    return rew, {"task_id": TID, "reward": rew, "exact_match": bool(rew), "correct": ok_n, "total": n,
                 "accuracy": round(ok_n / n, 4), "component_hits": ch, "component_total": 2 * n, "error": None, "per_case": pc}


def main(argv=None):
    ws, ld = Path(os.environ.get("VLE_WORKSPACE_DIR", "/workspace")), Path(os.environ.get("VLE_LOG_DIR", "/logs/verifier"))
    ap = argparse.ArgumentParser()
    ap.add_argument("--answer", "--pred", dest="a", type=Path, default=ws / "answer.json")
    ap.add_argument("--gt", type=Path, default=DEF_GT)
    ap.add_argument("--log-dir", type=Path, default=ld)
    ap.add_argument("--reward", type=Path)
    ap.add_argument("--report", type=Path)
    args = ap.parse_args(argv)
    try: rew, rep = grade(args.a, args.gt)
    except Exception as e: rew, rep = _err(f"Err: {e}")
    rew = int(rew == 1); rep["reward"] = rew
    txt = json.dumps(rep, indent=2, ensure_ascii=True) + "\n"
    for p, c in ((args.reward or args.log_dir / "reward.txt", f"{rew}\n"), (args.report or args.log_dir / "report.json", txt)):
        try: p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c, encoding="utf-8")
        except Exception: pass
    print(txt, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
