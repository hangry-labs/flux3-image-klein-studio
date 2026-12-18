"""Resident Nunchaku Lite worker. The HTTP process never imports Torch."""

import hashlib
import os
import time
import traceback

from PIL import Image, ImageStat

from .build_info import offline_default
from .model_catalog import LITE_ID, LITE_REVISION

WORKSPACE_IDLE_SECONDS = 1.0


def trim_workspace(torch, report, reason):
    """Return unused CUDA blocks without releasing live model tensors."""
    start = time.perf_counter()
    torch.cuda.synchronize()
    before = {
        "allocated_bytes": torch.cuda.memory_allocated(),
        "reserved_bytes": torch.cuda.memory_reserved(),
    }
    torch.cuda.empty_cache()
    report["last_workspace_trim"] = {
        "reason": reason,
        "before": before,
        "after": {
            "allocated_bytes": torch.cuda.memory_allocated(),
            "reserved_bytes": torch.cuda.memory_reserved(),
        },
        "seconds": time.perf_counter() - start,
    }


def references(settings):
    if "_reference_path" not in settings:
        return None
    images = []
    for path, metadata in zip(
        settings.get("_reference_paths", [settings["_reference_path"]]),
        settings.get("references", [settings["reference"]]),
        strict=True,
    ):
        with Image.open(path) as source:
            image = source.convert("RGB")
        if hashlib.sha256(image.tobytes()).hexdigest() != metadata["pixel_sha256"]:
            raise RuntimeError("Reference image does not match its recipe")
        images.append(image)
    return images[0] if len(images) == 1 else images


def serve(connection):
    os.environ.setdefault(
        "PYTORCH_ALLOC_CONF",
        os.getenv("PYTORCH_CUDA_ALLOC_CONF") or "expandable_segments:True",
    )
    import torch

    from .lite_backend import load_lite

    pipe = None
    report = {"backend": "nvfp4"}
    cache_dirty = False
    previous_workload = 0
    while True:
        try:
            if cache_dirty and not connection.poll(WORKSPACE_IDLE_SECONDS):
                trim_workspace(torch, report, "idle")
                cache_dirty = False
            settings = connection.recv()
        except EOFError:
            break
        try:
            if pipe is None:
                connection.send({"phase": "loading"})
                pipe, vae = load_lite(offline_default())
            if operation := settings.get("_operation"):
                trim_workspace(torch, report, operation)
                cache_dirty = False
                connection.send({"phase": "completed", "report": report})
                continue
            reference = references(settings)
            workload = settings["width"] * settings["height"] + sum(
                ref["width"] * ref["height"] for ref in settings.get("references", [])
            )
            if cache_dirty and workload < previous_workload:
                trim_workspace(torch, report, "smaller-workload")
                cache_dirty = False
            if settings.get("vae_tiling"):
                vae.enable_tiling()
            else:
                vae.disable_tiling()
            connection.send({"phase": "generating"})
            torch.cuda.synchronize()
            start = time.perf_counter()
            with torch.inference_mode():
                image = pipe(
                    prompt=settings["prompt"],
                    width=settings["width"],
                    height=settings["height"],
                    num_inference_steps=settings["steps"],
                    generator=torch.Generator().manual_seed(settings["seed"]),
                    output="images",
                    **({"image": reference} if reference is not None else {}),
                )[0].convert("RGB")
            torch.cuda.synchronize()
            seconds = time.perf_counter() - start
            report["allocator_after_generation"] = {
                "allocated_bytes": torch.cuda.memory_allocated(),
                "reserved_bytes": torch.cuda.memory_reserved(),
            }
            if (
                image.size != (settings["width"], settings["height"])
                or max(ImageStat.Stat(image).stddev) <= 0
            ):
                raise RuntimeError("The NVFP4 worker returned an invalid image.")
            recipe = {
                key: value for key, value in settings.items() if not key.startswith("_")
            }
            recipe.update(
                backend="nvfp4",
                model=LITE_ID,
                revision=LITE_REVISION,
                guidance_scale=1.0,
            )
            cache_dirty = True
            previous_workload = workload
            connection.send(
                {
                    "phase": "completed",
                    "pixels": image.tobytes(),
                    "size": image.size,
                    "recipe": recipe,
                    "seconds": seconds,
                    "report": report,
                }
            )
        except Exception:
            traceback.print_exc()
            connection.send(
                {
                    "phase": "failed",
                    "error": "Nunchaku Lite generation failed. Check the studio log.",
                }
            )
            break
    connection.close()
