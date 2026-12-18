"""Load FLUX.3 Nunchaku Lite with the checksum-verified local CUDA kernel."""

import hashlib
import sys
from unittest.mock import patch

from .model_assets import lite_assets
from .model_catalog import DEFAULT_VAE_TILE_SIZE, KERNEL_REPOSITORY

KERNEL_FILES = {
    "__init__.py": "d1e7ab23026ebff46f6153f2b8b6004a217b32c78893c67169b41b7c3474ec7b",
    "_nunchaku_lite_kernels_cuda_c1b1dfd_dirty.abi3.so": "3a9f08167a5dd10f164e4cbef4452085b123019587bc26ef615546e6e5789e82",
    "_ops.py": "306405a83de9aafbd12205f31c5d5083088aad7d444dd9adc74e03f8573412cc",
    "interface.py": "2b276daac3a51ea611376417f4d7eef9c79d711c4e0c73a3f86e14566590d659",
}
MODEL_FILES = {
    "transformer/diffusion_pytorch_model.safetensors": "77438c34caaae7a57f43e5113f7428f92950ea08df0d4eed6e380408a4d4e0e0",
    "text_encoder/model.safetensors": "7293e94ae9697ce578e99dc0203888f87a3ae9085f053c3f7922550e504f43be",
    "vae/diffusion_pytorch_model.safetensors": "d64f3a68e1cc4f9f4e29b6e0da38a0204fe9a49f2d4053f0ec1fa1ca02f9c4b5",
}


def verify_files(root, checksums):
    for name, expected in checksums.items():
        with (root / name).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise RuntimeError(f"Unexpected bytes in the pinned file {name}.")


def load_lite(offline):
    if sys.platform != "linux":
        raise RuntimeError(
            "Nunchaku Lite NVFP4 uses the Linux CUDA kernel. Run it in Docker or WSL2."
        )
    import os
    import kernels
    import torch

    if not torch.cuda.is_available() or torch.cuda.get_device_capability()[0] < 10:
        raise RuntimeError("Nunchaku Lite NVFP4 requires a Blackwell CUDA GPU.")
    model, variant = lite_assets(offline)
    verify_files(variant, KERNEL_FILES)
    verify_files(model, MODEL_FILES)

    def get_kernel(repository, *, version=None, **_):
        if repository != KERNEL_REPOSITORY or version != 2:
            raise RuntimeError("The model requested a different CUDA kernel.")
        return kernels.get_local_kernel(variant, backend="cuda")

    local = {"local_files_only": True, "use_safetensors": True}
    with (
        patch.dict(os.environ, {"DIFFUSERS_TRUST_REMOTE_KERNELS": "true"}),
        patch.object(kernels, "get_kernel", get_kernel),
    ):
        # Diffusers reads the kernel trust setting when it is first imported.
        from diffusers import (
            AutoencoderKLFlux2,
            Flux3Transformer2DModel,
            ModularPipeline,
        )
        from transformers import Qwen3VLForConditionalGeneration, Qwen3VLProcessor

        blocks = ModularPipeline.from_pretrained(
            str(model), local_files_only=True
        ).blocks
        blocks.sub_blocks.pop("prompt_upsampler")
        pipe = blocks.init_pipeline(str(model))
        transformer = Flux3Transformer2DModel.from_pretrained(
            str(model / "transformer"), dtype=torch.bfloat16, **local
        )

    layers = sum(
        type(module).__name__ == "SVDQW4A4Linear" for module in transformer.modules()
    )
    if layers != 258:
        raise RuntimeError(f"Expected 258 NVFP4 SVDQ layers, found {layers}.")
    text_encoder = Qwen3VLForConditionalGeneration.from_pretrained(
        str(model / "text_encoder"),
        dtype=torch.bfloat16,
        device_map={"": "cuda:0"},
        **local,
    )
    if not getattr(text_encoder, "is_loaded_in_4bit", False):
        raise RuntimeError("Expected the bundled NF4 text encoder.")
    tokenizer = Qwen3VLProcessor.from_pretrained(
        str(model / "text_encoder"), local_files_only=True
    )
    vae = AutoencoderKLFlux2.from_pretrained(
        str(model / "vae"), dtype=torch.float32, **local
    )
    pipe.update_components(
        transformer=transformer, text_encoder=text_encoder, tokenizer=tokenizer, vae=vae
    )
    pipe.to("cuda")
    for name, module in (
        ("transformer", transformer),
        ("text encoder", text_encoder),
        ("VAE", vae),
    ):
        devices = {parameter.device.type for parameter in module.parameters()}
        if devices != {"cuda"}:
            raise RuntimeError(f"Expected all {name} parameters on CUDA.")
    vae.tile_sample_min_size = DEFAULT_VAE_TILE_SIZE
    vae.tile_latent_min_size = DEFAULT_VAE_TILE_SIZE // (
        2 ** (len(vae.config.block_out_channels) - 1)
    )
    return pipe, vae
