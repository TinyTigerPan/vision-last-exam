#!/usr/bin/env bash
# Reference oracle for comm-hanzi-ductus-001.
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "attributions": {
    "excerpt_01": "writer_12",
    "excerpt_02": "writer_04",
    "excerpt_03": "writer_14",
    "excerpt_04": "writer_08",
    "excerpt_05": "writer_02",
    "excerpt_06": "writer_13",
    "excerpt_07": "writer_10",
    "excerpt_08": "writer_06",
    "excerpt_09": "writer_15",
    "excerpt_10": "writer_12",
    "excerpt_11": "writer_03",
    "excerpt_12": "writer_08",
    "excerpt_13": "writer_14",
    "excerpt_14": "writer_02",
    "excerpt_15": "writer_04",
    "excerpt_16": "writer_13"
  }
}
EOF
