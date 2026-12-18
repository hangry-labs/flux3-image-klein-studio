"""Export runtime model pins or populate the optional local full image cache."""

import argparse
import hashlib
import json
from pathlib import Path

from flux3_image_klein_studio.model_assets import GGUF_FILES, gguf_assets, lite_assets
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
        "stable_diffusion_cpp_revision": GGUF_RUNTIME_REVISION,
        "nunchaku_kernel": {
            "repo_id": KERNEL_REPOSITORY,
            "revision": KERNEL_REVISION,
            "variant": KERNEL_VARIANT,
        },
    }


def prefetch():
    gguf = gguf_assets(False)
    lite, kernel = lite_assets(False)
    files = []
    for name, paths in (
        ("gguf", list(gguf.items())),
        (
            "nvfp4",
            [
                (path.relative_to(lite).as_posix(), path)
                for path in sorted(lite.rglob("*"))
                if path.is_file()
            ],
        ),
        (
            "cuda_kernel",
            [(path.name, path) for path in sorted(kernel.iterdir()) if path.is_file()],
        ),
    ):
        for filename, path in paths:
            with path.open("rb") as handle:
                digest = hashlib.file_digest(handle, "sha256").hexdigest()
            files.append(
                {
                    "kind": name,
                    "path": filename,
                    "size": path.stat().st_size,
                    "sha256": digest,
                }
            )
    return {**model_pins(), "files": files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pins-only", action="store_true")
    parser.add_argument(
        "--output", type=Path, default=Path("/opt/klein-models/manifest.json")
    )
    options = parser.parse_args()
    result = model_pins() if options.pins_only else prefetch()
    output = options.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
