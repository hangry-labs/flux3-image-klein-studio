"""Start the studio, provision a model, or generate an image locally."""

import argparse
import hashlib
import json
import os
import sys
import threading
from pathlib import Path
from uuid import uuid4

from .model_catalog import BACKENDS, DEFAULT_BACKEND, DEFAULT_STEPS, FLUX_LICENSE_URL

DEFAULT_PROMPT = "A glass robot tending orchids in a sunlit greenhouse, cinematic lighting, highly detailed"


def parser():
    root = argparse.ArgumentParser(description=__doc__)
    commands = root.add_subparsers(dest="command", required=True)
    serve = commands.add_parser("serve", help="Start the local browser studio")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=7860)
    serve.add_argument("--output-dir", type=Path, default=Path("outputs/studio"))
    for name in ("download", "doctor"):
        command = commands.add_parser(name)
        command.add_argument("--backend", choices=BACKENDS, default=DEFAULT_BACKEND)
    command = commands.add_parser("generate")
    command.add_argument("--backend", choices=BACKENDS, default=DEFAULT_BACKEND)
    command.add_argument("--prompt", default=DEFAULT_PROMPT)
    command.add_argument("--steps", type=int, default=DEFAULT_STEPS)
    command.add_argument("--seed", type=int, default=12345)
    command.add_argument("--width", type=int, default=1024)
    command.add_argument("--height", type=int, default=1024)
    command.add_argument(
        "--vae-tiling", action=argparse.BooleanOptionalAction, default=False
    )
    command.add_argument("--reference-image", type=Path)
    command.add_argument("--output-dir", type=Path, default=Path("outputs"))
    command.add_argument("--offline", action="store_true")
    return root


def generate(arguments):
    from PIL import Image
    from PIL.PngImagePlugin import PngInfo

    from .residency import ModelWorker
    from .schemas import Generation

    if arguments.offline:
        os.environ["STUDIO_OFFLINE"] = "1"
    settings = Generation(
        **{
            key: getattr(arguments, key)
            for key in (
                "prompt",
                "width",
                "height",
                "steps",
                "seed",
                "backend",
                "vae_tiling",
            )
        }
    ).model_dump(exclude_none=True)
    if path := arguments.reference_image:
        with Image.open(path) as source:
            digest = hashlib.sha256(source.convert("RGB").tobytes()).hexdigest()
            width, height = source.size
        settings.update(
            _reference_path=str(path.resolve()),
            reference={"pixel_sha256": digest, "width": width, "height": height},
        )
    worker = ModelWorker()
    try:
        result = worker.generate(settings, lambda _phase: None, threading.Event())
    finally:
        worker.close()
    image = Image.frombytes("RGB", result["size"], result["pixels"])
    arguments.output_dir.mkdir(parents=True, exist_ok=True)
    metadata = PngInfo()
    metadata.add_text("generation", json.dumps(result["recipe"]))
    output = arguments.output_dir / f"generate-{arguments.seed}-{uuid4().hex[:8]}.png"
    image.save(output, pnginfo=metadata)
    print(
        json.dumps(
            {
                "image": str(output),
                "seconds": result["seconds"],
                "recipe": result["recipe"],
            },
            indent=2,
        )
    )


def main():
    arguments = parser().parse_args()
    if arguments.command == "serve":
        import uvicorn

        from .server import create_app

        uvicorn.run(
            create_app(arguments.output_dir), host=arguments.host, port=arguments.port
        )
    elif arguments.command == "download":
        from .model_assets import gguf_assets, lite_assets

        print(f"Review the FLUX model terms at {FLUX_LICENSE_URL}", file=sys.stderr)
        print(gguf_assets(False) if arguments.backend == "gguf" else lite_assets(False))
    elif arguments.command == "doctor":
        if arguments.backend == "gguf":
            from .gguf_backend import executable

            print(executable())
        else:
            import torch

            if (
                not torch.cuda.is_available()
                or torch.cuda.get_device_capability()[0] < 10
            ):
                raise SystemExit("Nunchaku Lite NVFP4 requires a Blackwell CUDA GPU.")
            print(torch.cuda.get_device_name())
    else:
        generate(arguments)
