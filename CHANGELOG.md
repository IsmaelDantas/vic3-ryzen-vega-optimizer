# Changelog

## [1.0.1] - 2026-12-31
- Fixed `NRoutes::LAND_ENTITIES_CUTOFF` and `NRoutes::NAVAL_ENTITIES_CUTOFF` from `0` to `1` (engine requires `> 0`), removing both `error.log` messages.
- Referenced `has_variable = fireworks_variable` under `always = no` in `city_vfx/01_fireworks.txt` to silence the unused-variable `error.log` warning while keeping O(1) evaluation.
- Switched `texture_streaming` to `true` in `pdx_settings.optimized.json` based on live 4-minute telemetry: on 9.6 GiB usable RAM + UMA Vega 8 + `FLAT_MAP_ZOOM_STEP = 5`, disabling streaming pinned ~3.27 GiB of unswappable GTT RAM and drove `zram0` to 99.4% saturation.
- Documented exact Steam Launch Options in `README.md`.

## [1.0.0] - 2026-12-31
- Initial release targeting **Victoria 3 `1.15.3 (Ivan-Chai)`**.
- Layer 1 (I/O): reduced autosaves, trimmed message feed, HDD-friendly `pdx_settings.optimized.json`, and Mesa RADV `run_vic3_optimized.sh`.
- Layer 2 (GPU/VRAM/GUI): `FLAT_MAP_ZOOM_STEP = 5`, `pdxwater.shader` Paper Map early-out, zeroed decorative 3D traffic/birds/city VFX, reduced FoW/highlight buffers, and neutralized infinite GUI animation loops.
- Layer 3 (CPU/L3-cache): aggressive pop consolidation with full cultural/religious preservation (`ASSIMILATION_RATE` and `CONVERSION_RATE` untouched), relaxed AI/JE update intervals, and decentralized-country filters in monthly/half-yearly/yearly `on_actions`.
