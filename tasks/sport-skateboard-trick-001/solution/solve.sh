#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "clips": {
    "clip_01": "hardflip",
    "clip_02": "inward_heelflip",
    "clip_03": "inward_heelflip",
    "clip_04": "varial_kickflip",
    "clip_05": "varial_kickflip",
    "clip_06": "360_flip",
    "clip_07": "kickflip",
    "clip_08": "hardflip",
    "clip_09": "360_flip",
    "clip_10": "heelflip"
  }
}
EOF
