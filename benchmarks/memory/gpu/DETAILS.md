# Memory details

NVIDIA GeForce RTX 5070 Ti, driver 621.14, shared Windows/WSL2 workstation.

Device samples cover pre-load baseline, load, residency, first request, warmups and measured calls. Additional peak is baseline minimum free minus the lowest free sample after startup. The generation peak covers measured calls. Failed cases retain partial telemetry in their archives.

Latest archive [2026-12-18-pilot](runs/2026-12-18-pilot.json) and [CSV](runs/2026-12-18-pilot.csv).

- `lite-memory-9b7f6404`. Launcher rejected an incorrect expected kernel wrapper checksum before load.
- `nvfp4-memory-48060c76`. CUDA_ERROR_OUT_OF_MEMORY at cuMemSetAccess during VAE decode.
- `nvfp4-memory-8ea14141`. Worker exited during load.

See the [methodology](../../README.md).
