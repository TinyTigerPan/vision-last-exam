#!/usr/bin/env bash
# Reference oracle for art-shibori-unfold-001.
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "matches": {
    "clip_01": "swatch_G",
    "clip_02": "swatch_D",
    "clip_03": "swatch_I",
    "clip_04": "swatch_B",
    "clip_05": "swatch_J",
    "clip_06": "swatch_A",
    "clip_07": "swatch_F",
    "clip_08": "swatch_C",
    "clip_09": "swatch_E",
    "clip_10": "swatch_H"
  }
}
EOF
