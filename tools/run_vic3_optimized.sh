#!/usr/bin/env bash
set -euo pipefail

# Victoria 3 Optimized Launcher for Linux Mint + AMD Radeon Vega 8 (Mesa RADV)
# Low-L3-cache, low-RAM/UMA iGPU, 5400 RPM HDD multitasking profile.

export AMD_VULKAN_ICD=RADV
if [[ -f /usr/share/vulkan/icd.d/radeon_icd.x86_64.json ]]; then
  export VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/radeon_icd.x86_64.json
fi
export MESA_SHADER_CACHE_DISABLE=false
export MESA_SHADER_CACHE_MAX_SIZE=2G
export MESA_SHADER_CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/vic3_mesa_shader_cache"
export RADV_PERFTEST=gpl
export vblank_mode=0

mkdir -p "${MESA_SHADER_CACHE_DIR}"

VIC3_BIN="${HOME}/.steam/debian-installation/steamapps/common/Victoria 3/binaries/victoria3"

if [[ "${1:-}" == "--direct" ]]; then
  if [[ ! -x "${VIC3_BIN}" ]]; then
    echo "Error: Victoria 3 binary not found at ${VIC3_BIN}" >&2
    exit 1
  fi
  echo "Launching Victoria 3 directly (bypasses Paradox Launcher to save ~300-500 MiB RAM)..."
  exec ionice -c 2 -n 4 nice -n 5 "${VIC3_BIN}" -gdpr-compliant
else
  echo "Launching Victoria 3 via Steam (AppID 529340)..."
  exec ionice -c 2 -n 4 nice -n 5 steam -applaunch 529340
fi
