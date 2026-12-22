# Third-party components

Hangry Labs application code is licensed under [Apache 2.0-NC](LICENSE). The application uses the
following model and runtime components, which retain their own licenses and notices.
This inventory does not assign one blanket license to the eventual container distribution.

| Component | Source / licensing reference |
| --- | --- |
| GGUF transformer | [Unsloth FLUX.3 Image Klein GGUF](https://huggingface.co/unsloth/flux-3-image-klein-GGUF) |
| GGUF text encoder | [Qwen3-VL-4B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF) |
| Lite NVFP4 checkpoint and VAE | [Lite Infer FLUX.3 Image Klein](https://huggingface.co/lite-infer/flux-3-image-klein-nunchaku-lite-nvfp4-r32) |
| Base model | [Black Forest Labs FLUX.3 Image Klein](https://huggingface.co/black-forest-labs/flux-3-image-klein) |
| GGUF inference runtime | [stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp) and its ggml submodule, MIT |
| CUDA kernel | [Nunchaku Lite kernels](https://huggingface.co/kernels/rootonchair/nunchaku-lite-kernels) |
| Torch inference libraries | [Diffusers](https://github.com/huggingface/diffusers), [Transformers](https://github.com/huggingface/transformers), [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes), [PyTorch](https://github.com/pytorch/pytorch), [Torchvision](https://github.com/pytorch/vision) |

The Linux GGUF runtime builds `sd-server` from stable-diffusion.cpp revision `4aaf34b9868d73d60405e241e1f448428e38f941` with `SD_SERVER_BUILD_FRONTEND=OFF` and links the matching pinned upstream inference libraries. The runtime ships its model and image API and the Studio provides the browser interface. The build collects native notices in `/app/licenses/stable-diffusion-cpp`, including libwebm, libwebp, CUTLASS, utf8proc, darts-clone, SageAttention, Oniguruma, stb, cpp-httplib, nlohmann/json and OpenSSL. The copied CUDA 12.6 and NCCL runtime libraries retain their upstream terms. [CUDA 12.6.3 EULA](licenses/NVIDIA-cuda-12.6.3-EULA.pdf)

The browser server uses [FastAPI](https://github.com/fastapi/fastapi) and
[Uvicorn](https://github.com/encode/uvicorn), retaining their MIT and BSD-3-Clause
licenses respectively. The studio shell follows Hangry Labs design conventions;
its product artwork and Hangry Labs logo are brand assets supplied for the project.
The agent endpoint uses the MIT-licensed [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk).

Installed packages and the Python/Debian base image retain their upstream license
files. The image downloads model data on demand into the user's persistent cache.
The Studio links to model terms before generation. The GGUF download keeps the
pinned Unsloth and Lite license and attribution files in the Hugging Face cache.
The Lite snapshot includes its license, notice, modification and Qwen license files.
Kernel files are acquired separately. [Model terms and attribution](licenses/models/README.md)


## Container publication evidence

Docker Hub uses a weight-free image. Operators can populate its persistent volume before first inference with `task model:download` or the Docker `download` command. Model use and distribution are governed by the FLUX Kommunity License and the terms of the relevant component. [FLUX Kommunity License](https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md)
The [benchmark guide](benchmarks/README.md) lists the tested pins.
The image includes `/app/licenses/runtime/inventory.json`, Python and Debian
license files, and exact Debian and reviewed wheel source archives under
`/app/runtime-sources`. Those files accompany the binary distribution. The manifest
binds the payload to the dependency inventory. CUDA and other NVIDIA components
retain their own redistribution terms.

The same layer that installs Triton excludes `ptxas`, `ptxas-blackwell`,
`cuobjdump`, `nvdisasm`, Triton's vendored CUPTI profiling libraries, and CUDA
compiler headers other than the driver header `cuda.h`. The standalone CUPTI
wheel retains `libcupti`, which PyTorch links, and drops the separate checkpoint,
performance and PC-sampling tools. The runtime retains
Triton's MIT notice and ships driver/runtime library notices separately from the
application license. The NVIDIA CUDA runtime wheels including cuDNN, cuSPARSELt,
NCCL and NVSHMEM keep the license files supplied by their packages under
`/app/licenses/runtime/python/`. [Triton 3.8.0 license](https://github.com/triton-lang/triton/blob/v3.8.0/LICENSE) · [CUDA Toolkit terms](https://docs.nvidia.com/cuda/archive/13.0.3/eula/index.html) · [cuDNN terms](https://docs.nvidia.com/deeplearning/cudnn/latest/reference/eula.html) · [cuSPARSELt terms](https://docs.nvidia.com/cuda/cusparselt/license.html)

The bundled NVSHMEM 3.4.5 notices also include the release's SDK supplement and third-party attributions. Pillow includes FreeType and its notices. [NVSHMEM 3.4.5 license](licenses/NVIDIA-NVSHMEM-3.4.5.txt) · [FreeType licensing](https://freetype.org/license.html)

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
