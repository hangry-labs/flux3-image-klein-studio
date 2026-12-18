# Pilot observations and diagnostics

## VAE tiling and image quality

The four-step UHD test generated at 3840×2160 with 512-pixel VAE tiles. Both runtimes rendered the requested scene, with broken or duplicated lettering in the inspected first images. Visual review found a substantial quality drop. UHD is recorded here as a successful tiled capacity test. Its quality result is observational because there was no paired untiled UHD decode or broader prompt set at this size. [Memory history](../memory/gpu/BENCHMARKS.md) · [Speed history](../speed/BENCHMARKS.md)

The Lite VAE comparison replayed the exact same 1536×1536 generation latent with and without 512-pixel tiles. Tiled replay reproduced the pipeline image pixel for pixel. It changed the blue glaze saturation and warmed the wood and pencil, with no obvious seams in this sample. The mean absolute RGB channel difference was 11.76 on an 8-bit scale. Peak CUDA allocation for the isolated VAE replay was 9,003.86 MiB untiled and 1,348.36 MiB tiled. Keep the photo-edit baseline untiled while color preservation in edits remains unmeasured. [Same-latent decode archive](2026-12-18-pilot-vae-decode.json)

### Tile size sweep on the 1536×1536 mug

The follow-up replayed the same saved latent through the Lite FP32 VAE at 25% overlap. The 512 px and untiled outputs matched their earlier RGB hashes exactly. GGUF used the same caption and fixed seed across native CUDA runs with the Qwen Q4_K_M encoder, four Euler steps and the default 50% overlap target. Timing repeats checked each GGUF tile size against its own sampled-memory render. Each backend uses its own untiled control. [Sweep archive](2026-12-19-vae-tile-sweep.json) · [CSV](2026-12-19-vae-tile-sweep.csv)

Larger tiles reduced the whole-frame RGB difference in both backends. On GGUF, 1024 px saved 4,146 MiB from the sampled peak, with a visible saturation shift. At 1280 px the image was closer to the control and the savings fell to 2,249 MiB.

| GGUF tile size | Mean RGB difference (0–255) | Additional peak VRAM (MiB) | Warm median (s) |
| --- | ---: | ---: | ---: |
| Off | 0.00 | 13,096 | 7.05 |
| 512 px | 9.09 | 7,378 | 8.40 |
| 768 px | 7.10 | 7,503 | 8.21 |
| 1024 px | 5.48 | 8,950 | 7.53 |
| 1280 px | 2.99 | 10,847 | 8.56 |

In Lite, 512 px raised the mean saturation of the selected blue glaze by 23.37 percentage points. The shift dropped to 4.63 points at 896 px, rose to 10.46 at 1280 px, and fell to 2.92 at 1472 px. The largest tile still shifted the wood color and saved 705 MiB of VAE peak allocation. Tile size changes which spatial regions the decoder sees and blends, so saturation in one region can move differently from the full-frame error.

This is a paired text-to-image study of one scene at one resolution. Lite memory and time measure the isolated decoder. GGUF memory is the sampled whole-device increase over the pre-worker baseline and its timings cover warmed native HTTP generation. These boundaries describe different workloads. UHD and photo-edit quality remain unmeasured by this sweep.

## Other pilot outcomes

- The official NVFP4 transformer with BF16 text encoder completed loading and denoising at 1024×1024 and 16 steps, then returned `CUDA_ERROR_OUT_OF_MEMORY` from `cuMemSetAccess` during VAE decode. The NF4 encoder configuration completed that workload. [Memory archive](../memory/gpu/runs/2026-12-18-pilot.json)
- GGUF with the earlier Unsloth encoder passed both same-worker repeats, both negative controls and fresh-worker pixel equality. The official Qwen encoder matched first-request pixels across the separate memory and speed workers in the four-step cases. The stock Lite case passed the changed-seed and changed-prompt controls but differed on both repeats and across restart. [Fixed-seed archive](../fixed-seed/runs/2026-12-18-pilot.json)
- Early smoke checks and launcher failures are retained alongside the successful qualifications. [Smoke archive](2026-12-18-pilot-smoke.json) · [Memory details](../memory/gpu/DETAILS.md)
