"""Export the model and kernel pins used by the on-demand image."""

import argparse
import json
from pathlib import Path

from flux3_image_klein_studio.model_assets import GGUF_FILES, GGUF_NOTICES
from flux3_image_klein_studio.model_catalog import (
    BACKENDS,
    GGUF_RUNTIME_REVISION,
    KERNEL_REPOSITORY,
    KERNEL_REVISION,
    KERNEL_VARIANT,
    checkpoint,
)


def model_pins():
    checkpoints = {}
    for backend in BACKENDS:
        repo_id, revision = checkpoint(backend)
        checkpoints[backend] = {"repo_id": repo_id, "revision": revision}
    return {
        "checkpoints": checkpoints,
        "gguf_files": {
            name: {"repo_id": repo, "revision": revision, "file": file}
            for name, (repo, revision, file) in GGUF_FILES.items()
        },
        "gguf_notices": [
            {"repo_id": repo, "revision": revision, "file": file}
            for repo, revision, file in GGUF_NOTICES
        ],
        "stable_diffusion_cpp_revision": GGUF_RUNTIME_REVISION,
        "nunchaku_kernel": {
            "repo_id": KERNEL_REPOSITORY,
            "revision": KERNEL_REVISION,
            "variant": KERNEL_VARIANT,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    options = parser.parse_args()
    output = options.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(model_pins(), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
