#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "decisions": {
    "clip_01": "onside",
    "clip_02": "offside",
    "clip_03": "onside",
    "clip_04": "offside",
    "clip_05": "offside",
    "clip_06": "onside",
    "clip_07": "offside",
    "clip_08": "offside",
    "clip_09": "onside",
    "clip_10": "onside",
    "clip_11": "offside",
    "clip_12": "offside",
    "clip_13": "onside",
    "clip_14": "onside"
  }
}
EOF
