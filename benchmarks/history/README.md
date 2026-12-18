# Pilot observations and diagnostics

## VAE tiling and image quality

The four-step UHD test generated at 3840×2160 with 512-pixel VAE tiles. Both runtimes rendered the requested scene, with broken or duplicated lettering in the inspected first images. Visual review found a substantial quality drop. UHD is recorded here as a successful tiled capacity test. Its quality result is observational because there was no paired untiled UHD decode or broader prompt set at this size. [Memory history](../memory/gpu/BENCHMARKS.md) · [Speed history](../speed/BENCHMARKS.md)

The Lite VAE comparison replayed the exact same 1536×1536 generation latent with and without 512-pixel tiles. Tiled replay reproduced the pipeline image pixel for pixel. It changed the blue glaze saturation and warmed the wood and pencil, with no obvious seams in this sample. The mean absolute RGB channel difference was 11.76 on an 8-bit scale. Peak CUDA allocation for the isolated VAE replay was 9,003.86 MiB untiled and 1,348.36 MiB tiled. Keep the photo-edit baseline untiled while color preservation in edits remains unmeasured. [Same-latent decode archive](2026-12-18-pilot-vae-decode.json)

## Other pilot outcomes

- The official NVFP4 transformer with BF16 text encoder completed loading and denoising at 1024×1024 and 16 steps, then returned `CUDA_ERROR_OUT_OF_MEMORY` from `cuMemSetAccess` during VAE decode. The NF4 encoder configuration completed that workload. [Memory archive](../memory/gpu/runs/2026-12-18-pilot.json)
- GGUF with the earlier Unsloth encoder passed both same-worker repeats, both negative controls and fresh-worker pixel equality. The official Qwen encoder matched first-request pixels across the separate memory and speed workers in the four-step cases. The stock Lite case passed the changed-seed and changed-prompt controls but differed on both repeats and across restart. [Fixed-seed archive](../fixed-seed/runs/2026-12-18-pilot.json)
- Early smoke checks and launcher failures are retained alongside the successful qualifications. [Smoke archive](2026-12-18-pilot-smoke.json) · [Memory details](../memory/gpu/DETAILS.md)
