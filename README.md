# Hangry Labs Image Studio

<p align="center"><strong>English</strong> · <a href="docs/README.nb.md">Norsk bokmål</a> · <a href="docs/README.pl.md">Polski</a> · <a href="docs/README.ja.md">日本語</a> · <a href="docs/README.zh.md">简体中文</a> · <a href="docs/README.es.md">Español</a></p>

<p align="center"><img src="assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

Generate and edit images locally with Black Forest Labs’ FLUX.3 Image Klein model. The browser Studio offers reference-based edits, a gallery with reusable recipes, and GPU controls. Apps and agents can connect through the OpenAI-compatible Images API or MCP.

[Project site and prompt gallery](https://hangry-labs.github.io/flux3-image-klein-studio/)

**GGUF Q4** is the default for its lower VRAM use. **Nunchaku Lite NVFP4** is an option on compatible Blackwell GPUs with more headroom. Start at 1024×1024 with the 16-step default. Choose four steps in Studio or the CLI for a quick preview. [Backend profiles and measured results](benchmarks/BENCHMARKS.md) · [Model card](https://huggingface.co/black-forest-labs/flux-3-image-klein)

Choose English, Norwegian Bokmål, Polish, Japanese, Simplified Chinese, or Spanish from the Studio header. You can also open a language URL such as `http://localhost:7861/pl`. Changing language keeps your current work. [Documentation index](docs/README.md)

Development version **v1.1.0-snapshot**.

## Run locally

The container targets Linux x86-64 with NVIDIA GPU access. Both backends were tested on an RTX 5070 Ti with 16 GiB VRAM. On Windows, use Docker Desktop with WSL 2 GPU support. On Linux, configure the NVIDIA Container Toolkit. [Docker Desktop GPU setup](https://docs.docker.com/desktop/features/gpu/) · [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)

### Use the Docker Hub image

To run the stable release, use the pinned image below and open **http://localhost:7861**. The selected backend downloads pinned model files to the persistent volume on first use. Review the model terms before starting a generation. [Docker Hub tags](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags) · [Model terms](licenses/models/README.md)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:v1.0.0@sha256:e4ee20afb6f96c33e001d291426846dade5cd5a97a88fdf874524cd4c8371c8d
```

`v1.0.0` and `v1.0.0_tiny` refer to the same on-demand image. Use `latest` or `latest_tiny` for rolling builds from `main`. Reuse the named volume when replacing the container to keep model caches, settings, and results saved to Gallery. [Container guide](docs/dockerhub.md)

### Build from source

From the repository root, start the browser Studio and open **http://localhost:7861**.

```shell
docker compose up --build -d studio
```

The Compose service binds to loopback and uses the same named data volume. Compose additionally maps the local `outputs/` directory for results. Use `STUDIO_PORT` to select a different host port or `STUDIO_DATA_VOLUME` to select another data volume. [Studio guide](docs/studio.md)

## Generate and refine

- **Generate** from a description. Use **Try a prompt** for a complete scene caption and a 16-step example. Choose a larger canvas based on available VRAM.
- **Refine** an uploaded image or send a generated result to Refine. For example, ask to change a blue mug to red while keeping the desk and lighting. Compare the result with its reference and select **Use this result** to continue editing.
- **Save to Gallery** when you want to keep an image and its recipe. Download PNG, lossless WebP, or JPEG, or reuse a saved recipe.
- **System** selects the backend, controls how long weights stay loaded, and shows GPU use. VAE tiling is off by default. Enable **Always on** or **Per resolution** to lower VAE memory use. When enabled, the runtime targets 1024×1024 tiles. Tiling can shift colors, so keep it off for edits where color matters. [Tiling results](benchmarks/history/README.md#tile-size-sweep-on-the-15361536-mug)

## Apps and agents

Use `http://localhost:7861/v1` for the Images API with model alias `flux3-image-klein`, or `http://localhost:7861/mcp/` for MCP Streamable HTTP. The browser, HTTP, and MCP share a GPU queue. API callers can choose an enabled image size and override the saved backend and tiling settings. [HTTP and MCP guide](docs/agent-api.md)

## Runtime commands

Check the runtime, optionally download the selected model ahead of time, or generate from the command line with Docker Compose.

```shell
docker compose run --rm studio doctor --backend gguf
docker compose run --rm studio download --backend gguf
docker compose run --rm studio generate --backend gguf --width 1024 --height 1024 --output-dir /app/persistent/outputs --prompt "A blue ceramic mug on a walnut desk"
```

With [Task](https://taskfile.dev/) installed, `task ui` starts the Studio. `task model:download BACKEND=gguf` and `task generate BACKEND=gguf` use the same Compose service. Use `BACKEND=nvfp4` to select Lite. Once the cache is populated, set `STUDIO_OFFLINE=1` for offline use. [CLI options and native Windows GGUF setup](docs/studio.md#cli-and-local-model-files)

## Benchmarks

Memory, speed, and fixed-seed checks have separate reports. Compare the backends, resolutions, and measured VRAM peaks before choosing settings. The reports distinguish warmed inference from first use and cover the quality trade-offs observed with tiling. [Methodology](benchmarks/README.md) · [Results](benchmarks/BENCHMARKS.md)

![Measured GPU memory use by backend and output size](benchmarks/memory.svg)

[Generation speed chart](benchmarks/speed.svg) · [Fixed-seed chart](benchmarks/fixed-seed.svg)

## Development and attribution

`task validate` checks source, release metadata, localization, and benchmark artifacts. `task docker:test-build` runs the CPU tests in the container build. [Validation](docs/validation.md) · [Build and release workflow](docs/RELEASING.md)

Apache 2.0-NC covers the Hangry Labs Studio application. Models, third-party software, and branded artwork have their own terms. [Application license](LICENSE) · [Notices](NOTICE) · [Third-party inventory](THIRD_PARTY.md) · [Model terms](licenses/models/README.md) · [Artwork](assets/README.md)

## Version history

<details>
<summary><strong>v1.1.0-snapshot development notes</strong></summary>

### v1.1.0-snapshot

Development version after `v1.0.0`. Rolling `latest` and `latest_tiny` tags follow `main`; immutable release tags remain unchanged.

- No changes recorded yet.

</details>

<details>
<summary><strong>v1.0.0 release notes</strong></summary>

### v1.0.0

The verified `v1.0.0` image is available on Docker Hub. [Stable startup command](#use-the-docker-hub-image)

- Generate and refine FLUX.3 images in the browser. Save images with reusable recipes and switch among six interface languages.
- Use GGUF Q4 by default or choose Nunchaku Lite NVFP4 on compatible Blackwell GPUs. Turn on 1024-pixel VAE tiling for all jobs or selected resolutions when VRAM is tight.
- Start at 16 steps for generation and editing. Try a prompt fills in a scene and an image size. Four steps remain available for quick previews in Studio and the CLI.
- Connect applications and agents through the OpenAI-compatible Images API and MCP. Both share the Studio GPU queue.
- Download model files on first use and keep them in the persistent volume when replacing the container.
- Explore the public prompt gallery and the GPU memory, speed, and fixed-seed benchmark reports.

</details>
