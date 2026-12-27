#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "clips": {
    "clip_01": "5156B",
    "clip_02": "5253B",
    "clip_03": "5255B",
    "clip_04": "5154B",
    "clip_05": "407C",
    "clip_06": "6243D",
    "clip_07": "109C",
    "clip_08": "5337D",
    "clip_09": "6245D",
    "clip_10": "207B"
  }
}
EOF
