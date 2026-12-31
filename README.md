# Ryzen & Vega Performance Optimizer (Victoria 3 1.15.x)

Mod de performance sob medida para **Victoria 3 (`1.15.3 Ivan-Chai`)**, projetado para hardware Linux nativo com:
- **CPU:** AMD Ryzen 5 3500U (4C/8T, **L3 cache de 4 MiB**)
- **GPU:** AMD Radeon Vega 8 (Mesa `radv` Vulkan, memória **UMA** compartilhada)
- **RAM:** ~9,6 GiB utilizáveis + `zram` LZ4 (preservando margem para navegador/YouTube em paralelo)
- **Disco:** HDD mecânico 5400 RPM (`/dev/sda`)

> **Preservação Cultural:** A consolidação agressiva de pops **não** altera `ASSIMILATION_RATE` nem `CONVERSION_RATE` (ambos permanecem no vanilla `0.002`). Apenas micro-pops são dissolvidos dentro de pops hospedeiros da **mesma cultura e mesma religião no mesmo estado**.

## Arquitetura em 3 Camadas

### 1. Zero-I/O & Multitarefa (`common/defines/99_ryzen_vega_io.txt` + `tools/`)
- `MAX_NUMBER_OF_AUTOSAVES = 2` (vanilla `5`), `DEAD_OBJ_UNDESTROYED_DAYS = 16` (vanilla `22`).
- Feed de mensagens reduzido (`MESSAGE_FEED_MAX_SHOWN = 5`, `TOAST_MESSAGE_TIME_SHOWN = 6.0`).
- `tools/pdx_settings.optimized.json`: `texture_streaming: true` (com `FLAT_MAP_ZOOM_STEP = 5`, evita travar ~3,3 GiB de GTT na RAM unificada da Vega 8 e impede o `zram0` de bater 99%) + `texture_quality: "low"`, `shader_quality: "low"`, `shadowmap_resolution: "disabled"`, `anti_aliasing: "DISABLED"`, `ssao: false`, `animated_portraits: false`, `telemetry_consent: false`.
- `tools/run_vic3_optimized.sh`: `AMD_VULKAN_ICD=RADV`, `RADV_PERFTEST=gpl`, cache de shaders persistente de `2G`, `ionice -c 2 -n 4` e `nice -n 5`. Suporta `--direct` para pular o Paradox Launcher e economizar ~300–500 MiB de RAM.

### 2. GPU / VRAM / GUI (Alívio para Vega 8 e RAM Unificada)
- **Paper Map antecipado:** `FLAT_MAP_ZOOM_STEP = 5` (vanilla `10`), `FLAT_MAP_FADE_SPEED = 10.0`, `papermap_layer fade_in=5`, `NFogOfWar::FADE_OUT_ZOOM_STEP = 5`.
- **Early-out no shader de água (`gfx/FX/pdxwater.shader`):** quando `_FlatmapLerp >= 0.999f`, pula o shader 3D de água/neblina e retorna diretamente o mapa de papel.
- **Tráfego 3D e VFX decorativos zerados:** `max_count = 0` em veículos rodoviários, trens, navios mercantes, dirigíveis e pássaros; `visible = { always = no }` em `city_vfx`; `fade_out=0` nas camadas de efeitos ambientais/sazonais. Frentes de batalha e frotas militares continuam visíveis de perto (`FRONT_ENTITIES_CUTOFF = 120`, `FLEET_DIORAMA_CUTOFF = 150`).
- **GUI estática:** `NGuiFlag` sem ondulação 3D; loops infinitos (`cogwheel_animation*`, `look_at_me_*`, `rotate_glow_*`) neutralizados em `gui/shared/animations.gui`.
- **Buffers reduzidos:** `NProvinceHighlight` (`1024×512`, 8 samples) e `NFogOfWar` (`512×256`, 4 samples).

### 3. CPU / Cache L3 de 4 MiB
- `NPops`: `POP_MERGE_START_POPS = 12000`, `POP_MERGE_MAX_TARGET_POPS = 35000`, `POP_DISSOLVE_MAX_TOTAL_SIZE = 250`, `BUCKET_MIGRATION_THRESHOLD = 2000`, `MARKET_MIGRATION_MIN_POP_FRACTION_TO_MOVE = 0.08`.
- `NCountry` / `NEconomy` / `NAI`: intervalos maiores para Journal Entries inativas, cooldown de contratação falha e atualização de orçamento da IA.
- `common/on_actions/`: filtro `NOT = { is_country_type = decentralized }` nos pulsos mensais, semestrais e anuais de países (pulando 158 nações descentralizadas em 1836).

## Estrutura do Repositório

- `mod/` — Pasta pura do mod, pronta para uso local e envio à **Steam Workshop** (usa `.metadata/metadata.json`, sem `.git` dentro).
- `tools/validate_mod.py` — Valida JSON, UTF-8 BOM, balanceamento de chaves `{}` e paridade de caminhos com o vanilla.
- `tools/sync_to_game.sh` — Espelha `mod/` para `~/.local/share/Paradox Interactive/Victoria 3/mod/vic3_ryzen_vega_optimizer/`.
- `tools/pdx_settings.optimized.json` — Perfil gráfico/sistema para Vega 8 + HDD.
- `tools/run_vic3_optimized.sh` — Script de inicialização Linux otimizado.

## Como Usar

```bash
# Validar e sincronizar para a pasta do jogo
python3 tools/validate_mod.py
./tools/sync_to_game.sh

# Executar via Steam (com Launcher)
./tools/run_vic3_optimized.sh

# Ou executar direto (economiza ~300-500 MiB RAM)
./tools/run_vic3_optimized.sh --direct
```

### Opções de Inicialização da Steam (Recomendado)
Para clicar em **Jogar** direto pela Steam com `RADV_PERFTEST=gpl` e `ionice`:
```bash
AMD_VULKAN_ICD=RADV RADV_PERFTEST=gpl MESA_SHADER_CACHE_MAX_SIZE=2G vblank_mode=0 ionice -c 2 -n 4 nice -n 5 %command%
```

No jogo, vá em **Configurações** e defina manualmente:
- **Limite de FPS (Framerate Cap):** `30` ou `40`
- **Autosave:** `Anual` (Yearly)

## Publicação na Steam Workshop

A pasta `mod/` já está limpa no formato oficial do Victoria 3 (`.metadata/metadata.json`). Quando quiser publicar:
1. Abra o **Paradox Launcher** → **All installed mods** → **Upload mod**.
2. Aponte para `~/.local/share/Paradox Interactive/Victoria 3/mod/vic3_ryzen_vega_optimizer`.
