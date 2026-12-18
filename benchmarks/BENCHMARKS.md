# Benchmark summaries

Four-step capacity tests and the initial 16-step comparisons remain separate within each suite.

| Suite | Latest archive | Results | Chart |
| --- | --- | --- | --- |
| GPU memory | [2026-12-18-pilot](memory/gpu/runs/2026-12-18-pilot.json) | [History](memory/gpu/BENCHMARKS.md) · [Details](memory/gpu/DETAILS.md) | [Chart](memory.svg) |
| Generation speed | [2026-12-18-pilot](speed/runs/2026-12-18-pilot.json) | [History](speed/BENCHMARKS.md) · [Details](speed/DETAILS.md) | [Chart](speed.svg) |
| Fixed seed | [2026-12-18-pilot](fixed-seed/runs/2026-12-18-pilot.json) | [History](fixed-seed/BENCHMARKS.md) · [Details](fixed-seed/DETAILS.md) | [Chart](fixed-seed.svg) |

## Four-step runtime pilot

Shared RTX 5070 Ti, batch one. Memory and latency come from separate workers.

| Runtime | Output | VAE tiles | Additional peak VRAM (MiB) | Warm median (s) |
| --- | --- | --- | ---: | ---: |
| GGUF · Qwen Q4_K_M | 1024×1024 | Off | 9,278 | 2.68 |
| GGUF · Qwen Q4_K_M | 1536×1536 | Off | 13,588 | 6.73 |
| GGUF · Qwen Q4_K_M | 1536×1536 | 512 px | 7,619 | 8.52 |
| Lite NVFP4 · NF4 | 1536×1536 | 512 px | 8,899 | 6.19 |
| GGUF · Qwen Q4_K_M | 3840×2160 | 512 px | 12,306 | 44.03 |
| Lite NVFP4 · NF4 | 3840×2160 | 512 px | 12,941 | 36.32 |

**GGUF Q4 is the studio default** with VAE tiling off. Nunchaku Lite NVFP4 is the planned option for systems with more available VRAM. UHD with tiling passed the capacity run for both backends and showed visible quality loss in the reviewed examples. [Studio direction and methodology](README.md) · [Quality observations and smoke tests](history/README.md)
