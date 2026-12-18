# Fixed seed benchmark history

Compare decoded RGB hashes within a worker, under a changed seed and prompt, and after restart. The checks apply to the listed encoder and runtime profiles on this stack.

| Run | Profile | Resolution | Steps | VAE tile (px) | Status | Primary repeat | Second repeat | Changed seed | Changed prompt | Fresh worker |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | GGUF · Unsloth encoder | 1024×1024 | 16 | — | passed | pass | pass | pass | pass | pass |
| [2026-12-18-pilot](runs/2026-12-18-pilot.json) | Lite NVFP4 · NF4 | 1024×1024 | 16 | — | failed | fail | fail | pass | pass | fail |
