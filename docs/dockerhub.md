<p align="center"><img src="https://raw.githubusercontent.com/hangry-labs/flux3-image-klein-studio/main/assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

# Hangry Labs Image Studio

<p align="center"><strong>English</strong> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.nb.md">Norsk bokmål</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.pl.md">Polski</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.ja.md">日本語</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.zh.md">简体中文</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.es.md">Español</a></p>

Generate and edit images locally with FLUX.3 Image Klein. Use the browser Studio for generation, reference-based edits, and saved recipes, or connect apps and agents through the Images API and MCP.

Choose English, Norwegian Bokmål, Polish, Japanese, Simplified Chinese, or Spanish from the Studio header. Switching languages keeps your current work.

## Quick start

Use Docker with NVIDIA GPU access and Linux x86-64 containers. The Studio was tested on an RTX 5070 Ti with 16 GiB VRAM. Windows uses Docker Desktop with WSL 2 GPU support. Linux uses the NVIDIA Container Toolkit. [Windows setup](https://docs.docker.com/desktop/features/gpu/) · [Linux setup](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)

To run the stable release, use the pinned image below and open **http://localhost:7861**. You can also build the image from source. [Docker Hub tags](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags) · [Build from source](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/README.md#build-from-source)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:v1.0.0@sha256:e4ee20afb6f96c33e001d291426846dade5cd5a97a88fdf874524cd4c8371c8d
```

Review the model terms, then describe an image and select **Generate image**. The first use of each backend downloads the pinned files into the mounted volume. It can also take longer while the model loads and CUDA kernels initialize. [Model terms](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md)

## What you can do

- **Generate** square, portrait, and landscape images. Start at 1024×1024 with 16 steps.
- **Refine** an uploaded image or generated result. Describe the changes and compare the result with its reference.
- **Save to Gallery** and reopen saved recipes. Download PNG, lossless WebP, or JPEG.
- **Choose a backend** in System. GGUF Q4 is the default. Lite NVFP4 requires a compatible Linux Blackwell CUDA runtime and more VRAM for comparable settings.
- **Adjust VRAM use** with optional VAE tiling and model unload controls. Tiling defaults to off and can change colors when enabled. [Measured memory use and quality observations](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/benchmarks/BENCHMARKS.md)

## Refine an image

Select **Send to Refine** on a result or open the Refine tab and choose a reference. Give an instruction such as “Change the blue mug to red while keeping the desk and lighting.” Compare the result, then choose **Use this result** to continue editing. Keep tiling off when color preservation matters. [Studio guide](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/studio.md#generate-refine-and-save)

## Keep your work

Reuse `flux3_image_klein_studio_data` mounted at `/app/persistent` when replacing the container. It holds model caches and settings. With `docker run`, saved Gallery images and recipes are under `/app/persistent/outputs/studio` in the named volume. With Compose, they are under `outputs/studio/` on the host. Unsaved previews are temporary.

To download the default backend before your first generation, use the same volume. Once the desired backend has been cached, you can add `-e STUDIO_OFFLINE=1` to the start command.

```shell
docker run --rm -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:v1.0.0@sha256:e4ee20afb6f96c33e001d291426846dade5cd5a97a88fdf874524cd4c8371c8d download --backend gguf
```

## Apps and agents

Use `http://localhost:7861/v1` for the Images API with model alias `flux3-image-klein`, or `http://localhost:7861/mcp/` for MCP. Browser and API jobs share a GPU queue. The start command binds the service to loopback. [HTTP and MCP guide](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/agent-api.md)

## Images and updates

| Tags | Contents |
| --- | --- |
| `latest`, `latest_tiny` | Two aliases for the same on-demand image built from `main` |
| Versioned tags such as `v1.0.0`, `v1.0.0_tiny` | Matching aliases once the corresponding source release is published |

**Publication status:** `v1.0.0` and `v1.0.0_tiny` are available on Docker Hub and point to the same verified image index.

Generate locally after downloading the assets. Apache-2.0 covers the Studio code. Models and other components retain their own terms. [Source repository](https://github.com/hangry-labs/flux3-image-klein-studio) · [Release workflow](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/RELEASING.md) · [Third-party notices](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/THIRD_PARTY.md) · [Model terms](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md)
