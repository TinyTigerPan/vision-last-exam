#!/usr/bin/env bash
# Reference oracle for forensics-tape-chronology-001.
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "cases": {
    "case_01": ["D", "A", "E", "C", "B"],
    "case_02": ["C", "F", "A", "E", "B", "D"],
    "case_03": ["E", "B", "F", "C", "D", "A"],
    "case_04": ["B", "D", "A", "F", "C", "E"],
    "case_05": ["A", "D", "B", "E", "C"],
    "case_06": ["E", "C", "A", "B", "D"]
  }
}
EOF
