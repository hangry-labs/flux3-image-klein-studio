# Backends and features

| Runtime | Profile | Studio role |
| --- | --- | --- |
| stable-diffusion.cpp CUDA | Unsloth UD-Q4_K_XL and official Qwen Q4_K_M | Default |
| Diffusers CUDA | Nunchaku Lite rank-32 NVFP4 and bundled NF4 | Optional |

The [benchmark archive](../benchmarks/BENCHMARKS.md) covers text-to-image. The inherited Refine page provides the reference-image workflow. Gallery storage remains opt-in. FLUX.2-specific adapters require a separate FLUX.3 port. [Adapter status](lora.md)
