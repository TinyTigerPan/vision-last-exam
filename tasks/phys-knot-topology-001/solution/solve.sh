#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "clips": {
    "clip_01": "knot",
    "clip_02": "unknot",
    "clip_03": "unknot",
    "clip_04": "knot",
    "clip_05": "unknot",
    "clip_06": "knot",
    "clip_07": "knot",
    "clip_08": "unknot",
    "clip_09": "knot",
    "clip_10": "unknot"
  }
}
EOF
