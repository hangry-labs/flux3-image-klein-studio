# FLUX.3 Image Klein Studio benchmarks

The December 18, 2026 runtime pilot follows the FLUX.2 Klein Studio method of measuring GPU memory, generation speed and fixed-seed behavior independently. Each resolution and runtime profile starts in a fresh worker on a shared RTX 5070 Ti workstation. GGUF runs in native Windows CUDA and the Torch profiles run in Docker Desktop with WSL2. The results describe complete runtime profiles, including their encoders and VAE implementations. [Benchmark index](BENCHMARKS.md)

## Studio direction

**GGUF Q4 is the default.** The Unsloth UD-Q4_K_XL denoiser and official Qwen Q4_K_M text encoder completed the four-step 1024×1024 and 1536×1536 tests with untiled decoding. Those runs support the untiled default for the sizes tested. [Memory history](memory/gpu/BENCHMARKS.md) · [Speed history](speed/BENCHMARKS.md)

**Nunchaku Lite NVFP4 is an optional backend for systems with more available VRAM.** It had lower warmed latency and higher sampled VRAM demand than GGUF in the matched tiled 1536×1536 and UHD profiles. The studio UI and invocation parameters select GGUF or Nunchaku Lite NVFP4. [Speed history](speed/BENCHMARKS.md) · [Memory history](memory/gpu/BENCHMARKS.md)

**VAE tiling stays off by default.** The available modes are Off, Always on and Custom per resolution. Enabled tiling targets 1024×1024 pixels based on the follow-up 1536×1536 sweep. Both tiled UHD examples showed a visible quality drop in review, including faulty mug lettering. Treat tiled UHD as a capacity result and avoid recommending tiling for large images on that evidence. The same-latent 1536×1536 comparison separately showed a color shift from tiled decoding. The UHD comparison used distinct generation runs and only tiled decoding. Photo-edit color preservation and untiled UHD remain unmeasured. [Quality observations](history/README.md)

## Workload

- Distilled FLUX.3 Image Klein text-to-image, one image per request, guidance 1.0 and no prompt upsampling. Each case records its full caption, seed schedule, output size, step count and tile size. The main caption describes a mug with lettering, a pencil and a cloth. UHD uses a landscape variant. The fixed-seed suite also uses a changed caption and a second seed.
- Earlier backend comparisons use 16 steps at 1024×1024. The four-step pilot covers 1024×1024, 1536×1536 and UHD at 3840×2160. The December 18 tiled cases used 512-pixel VAE tiles after denoising. Diffusers used 25% overlap. The denoiser still processed the full image latent.
- Memory runs use two warmups and two measured requests, with one measured request at UHD. Speed runs use two warmups followed by five timed calls, with three at UHD. Readiness and the first request are recorded separately. Kernel and compiler caches can persist across fresh workers. Conditioning cache is disabled where recorded. The earliest GGUF memory run used the runtime default cache.
- The memory monitor targets 100 ms plus query overhead. Reported free VRAM comes from device samples. We estimate additional peak VRAM as the pre-load minimum free minus the lowest sampled free during load, residency, first request, warmups and measured generation. PyTorch allocated and reserved values are available separately for the measured Torch workers. Lazy Windows GGUF initialization can place load work inside the first request. Shared desktop activity and short unsampled peaks affect these numbers.
- Speed measures loopback HTTP time through the complete response containing the PNG. This includes encoding and the response transfer, while FLUX.2's pipeline timer used a different boundary. Native Windows and offline Docker loopback timings are labeled in the archives. Seed checks use decoded RGB pixels and confirm the changed-seed and changed-prompt controls independently. The tests do not qualify editing or infer fit on the RTX 5060 Ti.

## Runtime profiles

The tested GPU reported 16,303 MiB total, compute capability 12.0 and driver 621.14. The main GGUF profile uses stable-diffusion.cpp `4aaf34b9868d73d60405e241e1f448428e38f941`, CUDA RNG, Euler, the discrete scheduler and flow shift 6.93. It pairs the Unsloth UD-Q4_K_XL denoiser with the official Qwen Q4_K_M encoder and the reused upstream VAE. The earlier GGUF run with Unsloth's encoder has a separate profile. [Runtime revision](https://github.com/leejet/stable-diffusion.cpp/tree/4aaf34b9868d73d60405e241e1f448428e38f941) · [Denoiser revision](https://huggingface.co/unsloth/flux-3-image-klein-GGUF/tree/12ef13ce920d53f45fe805093910c899668b9e76) · [Qwen encoder revision](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF/tree/1cd86afb9a95c410a6038ab3b40d8b578c892266) · [VAE provenance](https://huggingface.co/unsloth/flux-3-image-klein-GGUF/tree/affde3246472311c236dbde7257652561ee59858)

Torch profiles use Diffusers 0.43.0, PyTorch 2.14.0+cu130, and FlashInfer 0.6.8.post1. The official NVFP4 transformer ran with separate BF16 and bitsandbytes NF4 encoder configurations. Lite used its bundled NF4 encoder, the FP32 VAE and the pinned Linux Nunchaku Lite kernel variant `torch214-cxx11-cu130-x86_64-linux`. The Lite benchmark ran offline with the model and kernel mounted read-only. The kernel artifact used in the test has SHA-256 `3a9f08167a5dd10f164e4cbef4452085b123019587bc26ef615546e6e5789e82`. [BFL NVFP4 revision](https://huggingface.co/black-forest-labs/flux-3-image-klein/tree/3b767ff9b5261d71645e2ec49d87d298d955238d/variants/nvfp4) · [Lite checkpoint revision](https://huggingface.co/lite-infer/flux-3-image-klein-nunchaku-lite-nvfp4-r32/tree/41345e3f5ea425ad377c495ab21bdb605e75a67b) · [Kernel revision](https://huggingface.co/rootonchair/nunchaku-lite-kernels/tree/d04512b422d7c9d029ae760449687fb09f33bf58)

## Archived runs and report commands

Suite folders contain `BENCHMARKS.md` histories, `DETAILS.md` for the latest archive and JSON/CSV snapshots under `runs/`. The JSON retains each worker case and its measurements. The charts summarize the latest archive for each suite. Smoke checks and the same-latent VAE experiment are in [history](history/README.md). Raw logs, device sample timelines and generated PNGs are local pilot artifacts.

The follow-up tile-size sweep compares the same 1536×1536 mug across several tile sizes. It records color differences against each backend's untiled control alongside memory and timing. [Tile size sweep](history/README.md#tile-size-sweep-on-the-15361536-mug)

```shell
task benchmark:report
task benchmark:plot
task benchmark:check
```

The tasks use `uv` and render from the archived records without loading models or running inference. `benchmark:check` verifies the generated files against those records. The archived runs predate the studio's production runtime and its benchmark entry points.
