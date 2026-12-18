# Speed benchmark history

Time spans loopback HTTP request start to receipt of the complete response containing the PNG. Median, range, mean and population standard deviation use measured requests after two warmups. Loading, first request and warmups are tracked separately. The speed runs use no periodic VRAM polling.

| Run | Profile | Resolution | Steps | VAE tile (px) | Status | Samples | First (s) | Median (s) | Min (s) | Max (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1024×1024 | 4 | — | passed | 5 | 5.77 | 2.68 | 2.65 | 2.69 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1536×1536 | 4 | — | passed | 5 | 9.72 | 6.73 | 6.66 | 6.78 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1536×1536 | 4 | 512 | passed | 5 | 12.00 | 8.52 | 8.38 | 10.09 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 1536×1536 | 4 | 512 | passed | 5 | 22.98 | 6.19 | 6.13 | 6.67 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 3840×2160 | 4 | 512 | passed | 3 | 47.42 | 44.03 | 43.78 | 44.60 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 3840×2160 | 4 | 512 | passed | 3 | 53.78 | 36.32 | 35.90 | 36.51 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1024×1024 | 16 | — | passed | 5 | 11.56 | 8.49 | 8.43 | 8.53 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Unsloth encoder | 1024×1024 | 16 | — | passed | 5 | 12.23 | 11.45 | 9.97 | 11.75 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 1024×1024 | 16 | — | passed | 5 | 24.35 | 6.38 | 6.28 | 7.04 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Official NVFP4 · NF4 | 1024×1024 | 16 | — | passed | 5 | 21.46 | 6.43 | 6.36 | 6.78 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Official NVFP4 · NF4 offline | 1024×1024 | 16 | — | passed | 5 | 20.76 | 6.18 | 6.14 | 6.57 |
