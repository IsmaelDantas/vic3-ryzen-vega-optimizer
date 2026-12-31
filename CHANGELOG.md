# Changelog

## [1.0.0] - 2026-12-31
- Initial release targeting **Victoria 3 `1.15.3 (Ivan-Chai)`**.
- Layer 1 (I/O): reduced autosaves, trimmed message feed, HDD-friendly `pdx_settings.optimized.json`, and Mesa RADV `run_vic3_optimized.sh`.
- Layer 2 (GPU/VRAM/GUI): `FLAT_MAP_ZOOM_STEP = 5`, `pdxwater.shader` Paper Map early-out, zeroed decorative 3D traffic/birds/city VFX, reduced FoW/highlight buffers, and neutralized infinite GUI animation loops.
- Layer 3 (CPU/L3-cache): aggressive pop consolidation with full cultural/religious preservation (`ASSIMILATION_RATE` and `CONVERSION_RATE` untouched), relaxed AI/JE update intervals, and decentralized-country filters in monthly/half-yearly/yearly `on_actions`.
