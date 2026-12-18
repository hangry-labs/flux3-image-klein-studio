# Memory benchmark history

Device samples cover pre-load baseline, load, residency, first request, warmups and measured calls. Additional peak is baseline minimum free minus the lowest free sample after startup. The generation peak covers measured calls. Failed cases retain partial telemetry in their archives.

| Run | Profile | Resolution | Steps | VAE tile (px) | Status | Baseline free (MiB) | Load device peak (MiB) | Min free (MiB) | Additional peak (MiB) | Generation device peak (MiB) | Generation reserved (MiB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1024×1024 | 4 | — | passed | 14551 | 1438 | 5273 | 9278 | 10723 | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1536×1536 | 4 | — | passed | 14561 | 1442 | 973 | 13588 | 15023 | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1536×1536 | 4 | 512 | passed | 14770 | 1226 | 7151 | 7619 | 8844 | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 1536×1536 | 4 | 512 | passed | 14829 | 8681 | 5930 | 8899 | 10064 | 8452 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 3840×2160 | 4 | 512 | passed | 14897 | 1099 | 2591 | 12306 | 13386 | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 3840×2160 | 4 | 512 | passed | 14627 | 8238 | 1686 | 12941 | 14308 | 12772 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Qwen Q4_K_M | 1024×1024 | 16 | — | passed | 14959 | 1038 | 5592 | 9367 | 10168 | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Unsloth encoder | 1024×1024 | 16 | — | passed | 13642 | 2354 | 4383 | 9259 | 9584 | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 1024×1024 | 16 | — | passed | 14750 | 8150 | 3073 | 11677 | 12923 | 11450 |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 1024×1024 | 16 | — | failed | 14747 | 1263 | 14733 | — | — | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Official NVFP4 · BF16 | 1024×1024 | 16 | — | failed | 13505 | 15636 | 167 | — | — | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Official NVFP4 · BF16 | 1024×1024 | 16 | — | failed | 13642 | 2624 | 13372 | — | — | — |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Official NVFP4 · NF4 | 1024×1024 | 16 | — | passed | 15116 | 9221 | 1399 | 13717 | 14497 | 13198 |
