# Third-party components

Application code is licensed under [Apache-2.0](LICENSE). The application uses the
following model and runtime components, which retain their own licenses and notices.
This inventory does not assign one blanket license to the eventual container distribution.

| Component | Source / licensing reference |
| --- | --- |
| GGUF transformer | [Unsloth FLUX.3 Image Klein GGUF](https://huggingface.co/unsloth/flux-3-image-klein-GGUF) |
| GGUF text encoder | [Qwen3-VL-4B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF) |
| Lite NVFP4 checkpoint and VAE | [Lite Infer FLUX.3 Image Klein](https://huggingface.co/lite-infer/flux-3-image-klein-nunchaku-lite-nvfp4-r32) |
| Base model | [Black Forest Labs FLUX.3 Image Klein](https://huggingface.co/black-forest-labs/flux-3-image-klein) |
| GGUF inference runtime | [stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp) and its ggml submodule |
| CUDA kernel | [Nunchaku Lite kernels](https://huggingface.co/kernels/rootonchair/nunchaku-lite-kernels) |
| Torch inference libraries | [Diffusers](https://github.com/huggingface/diffusers), [Transformers](https://github.com/huggingface/transformers), [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes), [PyTorch](https://github.com/pytorch/pytorch), [Torchvision](https://github.com/pytorch/vision) |

The Linux GGUF build uses the upstream CUDA image pinned by manifest digest in [Dockerfile](Dockerfile). The source revision is `4aaf34b9868d73d60405e241e1f448428e38f941`. MIT notices for stable-diffusion.cpp and ggml are included with the application. The CUDA libraries and other notices retain their upstream terms.

The browser server uses [FastAPI](https://github.com/fastapi/fastapi) and
[Uvicorn](https://github.com/encode/uvicorn), retaining their MIT and BSD-3-Clause
licenses respectively. The studio shell follows Hangry Labs design conventions;
its product artwork and Hangry Labs logo are brand assets supplied for the project.
The agent endpoint uses the MIT-licensed [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk).

Installed packages and the Python/Debian base image retain their upstream license
files. The downloaded model snapshot includes LICENSE.md. Kernel files are acquired
separately through the Hugging Face cache. Review complete transitive dependencies
and redistribution notices before publishing a container release or baking weights
into an image. Model licensing does not assign a license to this application's source.


## Container publication evidence

The local full build can prefetch both model profiles and the pinned Linux kernel.
The tiny build fetches requested assets into the persistent cache when needed.
Public Docker Hub tags use the tiny build. Model use and distribution are governed by the FLUX Kommunity License and the terms of the relevant component. [FLUX Kommunity License](https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md)
The [benchmark guide](benchmarks/README.md) lists the tested pins.
Both variants include `/app/licenses/runtime/inventory.json`, Python/Debian
license files and source-package identities. The workflow collects exact Debian
sources and reviewed wheel sources and bundles them in both application images
at `/app/runtime-sources`. There is no separate source image. The bundled
manifest and checksums describe the evidence;
they are not automatic legal approval. CUDA/NVIDIA components retain their own
redistribution terms. Source collection does not relicense the combined image.

The torch 2.14 CUDA wheel's libgomp ELF build ID matches AlmaLinux
`gcc-8.5.0-28.el8_10.alma.1`; the debuglink identifies the same build. The wheel's
binary hash differs after wheel repair and is checked independently. NumPy's
bundled Fortran/quadmath hashes match the reviewed Faster Qwen source inventory.
`tools/runtime_sources.toml` binds the reviewed versions, native hashes and source
archives. Dependency changes require updating this review.

Publication planning, release promotion, runtime license/source collection and
cache merge logic are adapted from Faster Qwen3 TTS Studio; the original MIT
notice is retained in `licenses/faster-qwen-MIT.txt`.

UI localization follows Faster Qwen's locale and persistence conventions and
reuses some shared translated phrases from its MIT-licensed catalogs. The same
retained MIT notice applies; product-specific translations and editor integration
are maintained in this repository.

## Supplemental notices for installed wheels

These exact installed wheels omit a license file from RECORD. The upstream
versioned license texts are retained under licenses/; this table fills only the
identified packaging gaps. Other versions require a fresh review.

| Package | Supplemental notice |
| --- | --- |
| kernels 0.18.1 | Hugging Face kernels, Apache-2.0; `licenses/kernels-Apache-2.0.txt`, from upstream v0.18.1/LICENSE. |
| tokenizers 0.23.3 | Hugging Face tokenizers, Apache-2.0; `licenses/tokenizers-Apache-2.0.txt`, from upstream v0.23.3/LICENSE. |
| cuda-toolkit 13.0.3.0 | NVIDIA metadata-only package: its RECORD contains only dist-info, no software payload. Installed NVIDIA component wheels supply their own license notices, collected separately. |
