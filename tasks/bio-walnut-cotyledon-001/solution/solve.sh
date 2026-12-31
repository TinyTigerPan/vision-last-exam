#!/usr/bin/env bash
# Reference oracle for bio-walnut-cotyledon-001.
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "matches": {
    "clip_01": "section_K",
    "clip_02": "section_D",
    "clip_03": "section_Q",
    "clip_04": "section_G",
    "clip_05": "section_M",
    "clip_06": "section_B",
    "clip_07": "section_P",
    "clip_08": "section_E",
    "clip_09": "section_R",
    "clip_10": "section_H"
  }
}
EOF
