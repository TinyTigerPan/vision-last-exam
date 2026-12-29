#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "decisions": {
    "clip_01": "offside",
    "clip_02": "onside",
    "clip_03": "onside",
    "clip_04": "offside",
    "clip_05": "offside",
    "clip_06": "onside",
    "clip_07": "offside",
    "clip_08": "onside",
    "clip_09": "onside",
    "clip_10": "offside",
    "clip_11": "offside",
    "clip_12": "onside",
    "clip_13": "offside",
    "clip_14": "onside",
    "clip_15": "offside",
    "clip_16": "onside"
  }
}
EOF
