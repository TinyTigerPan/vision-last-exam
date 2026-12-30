#!/usr/bin/env bash
# Reference oracle for forensics-overlapped-latent-001.
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "matches": {
    "case_01": ["ref_07", "ref_11"],
    "case_02": ["ref_05", "ref_08"],
    "case_03": ["ref_05", "ref_09"],
    "case_04": ["ref_02", "ref_02"],
    "case_05": ["ref_01", "ref_06"],
    "case_06": ["ref_05", "ref_10"],
    "case_07": ["ref_01", "ref_11"],
    "case_08": ["ref_05", "ref_05"],
    "case_09": ["ref_01", "ref_02"],
    "case_10": ["ref_04", "ref_10"]
  }
}
EOF
