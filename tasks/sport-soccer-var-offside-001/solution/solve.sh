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
    "clip_10": "offside"
  }
}
EOF
