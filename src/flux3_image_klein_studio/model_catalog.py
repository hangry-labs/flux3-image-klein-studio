"""Shared backend defaults and pinned public assets; no runtime imports."""

from typing import Literal

Backend = Literal["gguf", "nvfp4"]

DEFAULT_BACKEND = "gguf"
DEFAULT_STEPS = 16
DEFAULT_VAE_TILE_SIZE = 1024
FLUX_LICENSE_URL = (
    "https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md"
)
BACKENDS = ("gguf", "nvfp4")
MODEL_ID = "unsloth/flux-3-image-klein-GGUF"
MODEL_REVISION = "12ef13ce920d53f45fe805093910c899668b9e76"
QWEN_ID = "Qwen/Qwen3-VL-4B-Instruct-GGUF"
QWEN_REVISION = "1cd86afb9a95c410a6038ab3b40d8b578c892266"
LITE_ID = "lite-infer/flux-3-image-klein-nunchaku-lite-nvfp4-r32"
LITE_REVISION = "41345e3f5ea425ad377c495ab21bdb605e75a67b"
GGUF_RUNTIME_REVISION = "4aaf34b9868d73d60405e241e1f448428e38f941"
KERNEL_REPOSITORY = "rootonchair/nunchaku-lite-kernels"
KERNEL_REVISION = "d04512b422d7c9d029ae760449687fb09f33bf58"
KERNEL_VERSION = "v2"
KERNEL_VARIANT = "torch214-cxx11-cu130-x86_64-linux"


def checkpoint(backend):
    return (
        (LITE_ID, LITE_REVISION) if backend == "nvfp4" else (MODEL_ID, MODEL_REVISION)
    )
