# Running Hangry Labs Image Studio

Use `task ui` from the repository root, then open `http://127.0.0.1:7861`. Compose exposes the studio on loopback and accepts a `STUDIO_PORT` override. It uses an NVIDIA GPU and a dedicated `flux3_image_klein_studio_data` volume. First use of each backend downloads pinned model files into that volume. The UI links to the model terms before generation. [Model terms and attribution](../licenses/models/README.md)

## Generation settings

Open **System** to select **GGUF Q4** or **Nunchaku Lite NVFP4** and save the choice. GGUF is the default. Lite requires the Linux Blackwell CUDA stack. A backend switch takes effect at job admission, and the queue unloads the previous runtime before starting a job on the other backend.

Tiling defaults to **Off** and targets 1024×1024 pixel tiles when enabled. Select **Always on** for every request, or **Per resolution** and enter exact sizes such as `1536x1024, 1536x1536`. Images that fit within a single tile can be decoded in one pass. Four steps is the default. [Tiling quality and memory results](../benchmarks/history/README.md#tile-size-sweep-on-the-15361536-mug)

The bundled Linux GGUF binary uses CUDA 12.6. On Blackwell, the first render on an empty CUDA cache includes driver compilation as well as model loading. The Compose volume keeps the compiled kernels across worker unloads and container restarts. [NVIDIA Blackwell compatibility guide](https://docs.nvidia.com/cuda/blackwell-compatibility-guide/index.html)

## CLI and local model files

```shell
python -m flux3_image_klein_studio download --backend gguf
python -m flux3_image_klein_studio generate --backend gguf --width 1024 --height 1024 --steps 4
python -m flux3_image_klein_studio generate --backend nvfp4 --vae-tiling --output-dir outputs
```

Set `PYTHONPATH=src` for a source checkout. The Docker image builds `sd-server` with CUDA from pinned stable-diffusion.cpp source and uses its HTTP API behind the Hangry Labs UI. On Windows, set `STUDIO_SD_SERVER` to the CUDA executable and install the dependencies in `requirements-ui.txt` plus Pillow and `huggingface-hub`. `STUDIO_GGUF_MODEL_DIR` can point at a directory containing `transformer.gguf`, `text-encoder-qwen.gguf`, and `vae.safetensors`. Provision pinned assets with `download` or use an existing cache before setting `STUDIO_OFFLINE=1`.

For an offline local Lite snapshot, set `STUDIO_LITE_MODEL_DIR` to the model root and `STUDIO_LITE_KERNEL_DIR` to the kernel snapshot root containing `build/torch214-cxx11-cu130-x86_64-linux/`. The runtime verifies the kernel files before loading them.
