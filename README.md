# Hangry Labs Image Studio

![Hangry Labs Image Studio](assets/ui/header.webp)

Hangry Labs Image Studio runs Black Forest Labs' FLUX.3 Image Klein model locally. It uses **GGUF Q4** by default and offers **Nunchaku Lite NVFP4** for systems with more available VRAM. [Model terms](licenses/models/README.md)

See the [benchmark results](benchmarks/BENCHMARKS.md), [measurement guide](benchmarks/README.md), and the [VRAM](benchmarks/memory.svg), [speed](benchmarks/speed.svg) and [fixed-seed](benchmarks/fixed-seed.svg) charts.

## Run the development studio

On a Docker host with NVIDIA GPU access, build and start the studio with `task ui`. Open `http://127.0.0.1:7861`. The compose service uses a separate port and FLUX.3 volume so it can run alongside FLUX.2. It saves outputs in `outputs/`.

Choose **GGUF Q4** or **Nunchaku Lite NVFP4** in **System**. VAE tiling defaults to **Off**. When enabled, it targets 1024×1024 pixel tiles. **Always on** enables it for each request, and **Per resolution** enables it for the exact sizes you list. Queued jobs retain the settings they were submitted with.

The first use of a backend downloads its pinned model files to the persistent Docker volume. Review the model terms before starting a generation or running the optional prefetch command below.

```shell
task model:download BACKEND=gguf
task generate BACKEND=gguf WIDTH=1024 HEIGHT=1024 STEPS=4
task generate BACKEND=nvfp4 WIDTH=1024 HEIGHT=1024 STEPS=4
```

On Windows, the GGUF backend can also use a local CUDA `sd-server.exe`. Set `STUDIO_SD_SERVER` to its absolute path and run `python -m flux3_image_klein_studio serve --port 7861` with `src` on `PYTHONPATH` and the UI dependencies installed. [Runtime setup and parameters](docs/studio.md)

## Version history

Development version **v0.1.0-snapshot**.

<details>
<summary><strong>v0.1.0-snapshot development notes</strong></summary>

### v0.1.0-snapshot

- Port the FLUX.2 Studio UI, assets, queue and build layout to FLUX.3.
- Add GGUF and Nunchaku Lite NVFP4 backend selection and opt-in VAE tiling.
- Use on-demand model downloads, ship a headless GGUF server and omit NVIDIA developer tools from the runtime image.

</details>
