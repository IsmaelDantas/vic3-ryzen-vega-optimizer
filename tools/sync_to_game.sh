#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC_DIR="${REPO_ROOT}/mod/"
DST_DIR="${HOME}/.local/share/Paradox Interactive/Victoria 3/mod/vic3_ryzen_vega_optimizer/"

mkdir -p "${DST_DIR}"
rsync -a --delete "${SRC_DIR}" "${DST_DIR}"

echo "Synced clean mod to: ${DST_DIR}"
