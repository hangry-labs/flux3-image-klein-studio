# Running Hangry Labs Image Studio

Use `task ui` or `docker compose up --build -d studio` from the repository root, then open `http://localhost:7861`. If you use a Docker Hub image, follow the [container quick start](dockerhub.md#quick-start).

The service binds to loopback. Compose accepts `STUDIO_PORT` to change the host port and `STUDIO_DATA_VOLUME` to select another data volume. First use of each backend downloads pinned model files into that volume. The UI links to the model terms before generation. [Model terms and attribution](../licenses/models/README.md)

## Generate, refine, and save

In **Generate**, describe the subject, setting, and lighting. Generate and Refine start with 16 steps. Choose four steps for a quick preview. **Try a prompt** fills in a complete scene caption and a roughly megapixel canvas, with the default step count. **Random seed** is enabled initially. Turn it off to reuse a seed with the same settings. Save the image and recipe if you need the original result. [Fixed-seed results](../benchmarks/fixed-seed/BENCHMARKS.md) · [Model card](https://huggingface.co/black-forest-labs/flux-3-image-klein)

To edit, choose **Send to Refine** on a result or open **Refine** and upload a reference. Describe the change and identify what to preserve. Compare the reference and result side by side, then choose **Use this result** for another editing pass. Reference images add GPU work and memory. The benchmark tables describe text-to-image runs. [Benchmark scope](../benchmarks/README.md)

Check **Save result to gallery** before submitting a job to keep its image and recipe. Otherwise, the result is a temporary preview that you can download during the session. Downloads include PNG, lossless WebP, and JPEG.

## Files and GPU memory

The default Docker volume `flux3_image_klein_studio_data` is mounted at `/app/persistent`. It holds cached models and persistent Studio data. Compose mounts `./outputs` over `/app/persistent/outputs`. Gallery results from Compose live under `outputs/studio/` on the host. With the plain `docker run` command, the named volume holds those results as well.

In **System**, the model idle timeout defaults to five minutes. Set it to zero to unload after generation, or use **Unload now** to release loaded weights. The GPU monitor samples while System is visible.

## Generation settings

Open **System** to select **GGUF Q4** or **Nunchaku Lite NVFP4** and save the choice. GGUF is the default. Lite requires the Linux Blackwell CUDA stack. A backend switch takes effect at job admission, and the queue unloads the previous runtime before starting a job on the other backend.

Tiling defaults to **Off** and targets 1024×1024 pixel tiles when enabled. Select **Always on** for every request, or **Per resolution** and enter exact sizes such as `1536x1024, 1536x1536`. Images that fit within a single tile can be decoded in one pass. Tiling can alter colors, especially on large outputs. Keep it off when matching the reference colors matters. [Tiling quality and memory results](../benchmarks/history/README.md#tile-size-sweep-on-the-15361536-mug)

The bundled Linux GGUF binary uses CUDA 12.6. On Blackwell, the first render on an empty CUDA cache includes driver compilation as well as model loading. The Compose volume keeps the compiled kernels across worker unloads and container restarts. [NVIDIA Blackwell compatibility guide](https://docs.nvidia.com/cuda/blackwell-compatibility-guide/index.html)

## CLI and local model files

```shell
python -m flux3_image_klein_studio download --backend gguf
python -m flux3_image_klein_studio generate --backend gguf --width 1024 --height 1024
python -m flux3_image_klein_studio generate --backend nvfp4 --vae-tiling --output-dir outputs
```

Set `PYTHONPATH=src` for a source checkout. The Docker image uses a headless `sd-server` built from pinned stable-diffusion.cpp source and linked to the CUDA runtime. On Windows, set `STUDIO_SD_SERVER` to the absolute path of the CUDA executable and install the dependencies in `requirements-ui.txt` plus Pillow and `huggingface-hub`. Run `python -m flux3_image_klein_studio serve --port 7861` to start the Studio. `STUDIO_GGUF_MODEL_DIR` can point at a directory containing `transformer.gguf`, `text-encoder-qwen.gguf`, and `vae.safetensors`. Provision pinned assets with `download` or use an existing cache before setting `STUDIO_OFFLINE=1`.

For an offline local Lite snapshot, set `STUDIO_LITE_MODEL_DIR` to the model root and `STUDIO_LITE_KERNEL_DIR` to the kernel snapshot root containing `build/torch214-cxx11-cu130-x86_64-linux/`. The runtime verifies the kernel files before loading them.
