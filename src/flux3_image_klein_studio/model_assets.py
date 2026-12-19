"""Resolve pinned FLUX.3 assets or operator-supplied local snapshots."""

import os
from contextlib import suppress
from pathlib import Path

from .model_catalog import (
    KERNEL_REPOSITORY,
    KERNEL_REVISION,
    KERNEL_VARIANT,
    LITE_ID,
    LITE_REVISION,
    MODEL_ID,
    MODEL_REVISION,
    QWEN_ID,
    QWEN_REVISION,
)


GGUF_FILES = {
    "transformer.gguf": (
        MODEL_ID,
        MODEL_REVISION,
        "flux-3-image-klein-UD-Q4_K_XL.gguf",
    ),
    "text-encoder-qwen.gguf": (
        QWEN_ID,
        QWEN_REVISION,
        "Qwen3VL-4B-Instruct-Q4_K_M.gguf",
    ),
    "vae.safetensors": (
        LITE_ID,
        LITE_REVISION,
        "vae/diffusion_pytorch_model.safetensors",
    ),
}
GGUF_NOTICES = (
    (MODEL_ID, MODEL_REVISION, "LICENSE.md"),
    (MODEL_ID, MODEL_REVISION, "NOTICE.md"),
    (LITE_ID, LITE_REVISION, "LICENSE.md"),
    (LITE_ID, LITE_REVISION, "NOTICE.md"),
    (LITE_ID, LITE_REVISION, "MODIFICATIONS.md"),
)


def gguf_assets(offline):
    if directory := os.getenv("STUDIO_GGUF_MODEL_DIR"):
        paths = {name: Path(directory).resolve() / name for name in GGUF_FILES}
        if missing := [name for name, path in paths.items() if not path.is_file()]:
            raise RuntimeError(
                "Missing files in STUDIO_GGUF_MODEL_DIR: " + ", ".join(missing)
            )
        return paths
    from huggingface_hub import hf_hub_download
    from huggingface_hub.errors import LocalEntryNotFoundError

    for repo, revision, file in GGUF_NOTICES:
        # The image ships these texts too, so older offline model caches still work.
        with suppress(LocalEntryNotFoundError):
            hf_hub_download(
                repo, file, revision=revision, local_files_only=offline, token=False
            )

    return {
        name: Path(
            hf_hub_download(
                repo, file, revision=revision, local_files_only=offline, token=False
            )
        )
        for name, (repo, revision, file) in GGUF_FILES.items()
    }


def lite_assets(offline):
    from huggingface_hub import snapshot_download

    model = os.getenv("STUDIO_LITE_MODEL_DIR") or snapshot_download(
        LITE_ID,
        revision=LITE_REVISION,
        token=False,
        local_files_only=offline,
        allow_patterns=[
            "modular_model_index.json",
            "transformer/*",
            "text_encoder/*",
            "vae/*",
            "scheduler/*",
            "*LICENSE*",
            "*NOTICE*",
            "MODIFICATIONS.md",
        ],
    )
    kernel = os.getenv("STUDIO_LITE_KERNEL_DIR") or snapshot_download(
        KERNEL_REPOSITORY,
        repo_type="kernel",
        revision=KERNEL_REVISION,
        token=False,
        local_files_only=offline,
        allow_patterns=[f"build/{KERNEL_VARIANT}/*", "*LICENSE*", "*NOTICE*"],
    )
    return Path(model).resolve(), Path(kernel).resolve() / "build" / KERNEL_VARIANT
