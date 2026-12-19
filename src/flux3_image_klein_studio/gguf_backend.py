"""Owned stable-diffusion.cpp CUDA worker using the native image job API."""

import base64
import io
import json
import os
import re
import shutil
import socket
import subprocess
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import ProxyHandler, Request, build_opener

from PIL import Image

from .build_info import offline_default
from .model_assets import gguf_assets
from .model_catalog import (
    DEFAULT_STEPS,
    DEFAULT_VAE_TILE_SIZE,
    GGUF_RUNTIME_REVISION,
    MODEL_ID,
    MODEL_REVISION,
)
from .studio_worker import references


def executable():
    program = os.getenv("STUDIO_SD_SERVER", "sd-server")
    resolved = shutil.which(program)
    if not resolved:
        raise RuntimeError(
            "Install the CUDA sd-server build or set STUDIO_SD_SERVER to its path."
        )
    return Path(resolved).resolve()


class GGUFWorker:
    def __init__(self):
        self.process = None
        self.url = None
        self.http = build_opener(ProxyHandler({}))

    def request(self, route, payload=None):
        request = Request(self.url + route)
        if payload is not None:
            request.data = json.dumps(payload).encode()
            request.add_header("Content-Type", "application/json")
        with self.http.open(request, timeout=5) as response:
            return json.load(response)

    def start(self, cancelled, deadline):
        if self.process and self.process.poll() is None:
            return
        binary = executable()
        assets = gguf_assets(offline_default())
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            port = listener.getsockname()[1]
        self.url = f"http://127.0.0.1:{port}"
        env = os.environ.copy()
        library_dir = binary.parent / "lib"
        if os.name != "nt" and library_dir.is_dir():
            env["LD_LIBRARY_PATH"] = os.pathsep.join(
                filter(None, (str(library_dir), env.get("LD_LIBRARY_PATH")))
            )
        if env.get("XDG_CACHE_HOME") and "CUDA_CACHE_PATH" not in env:
            cache = Path(env["XDG_CACHE_HOME"]) / "gguf-cuda"
            try:
                cache.mkdir(parents=True, exist_ok=True)
            except OSError:
                pass
            else:
                env["CUDA_CACHE_PATH"] = str(cache.resolve())
        self.process = subprocess.Popen(
            [
                str(binary),
                "--listen-ip",
                "127.0.0.1",
                "--listen-port",
                str(port),
                "--eager-load",
                "--no-media-view",
                "--completed-ttl-seconds",
                "30",
                "--diffusion-model",
                str(assets["transformer.gguf"]),
                "--llm",
                str(assets["text-encoder-qwen.gguf"]),
                "--vae",
                str(assets["vae.safetensors"]),
                "--backend",
                "cuda0",
                "--cfg-scale",
                "1.0",
                "--steps",
                str(DEFAULT_STEPS),
                "--sampling-method",
                "euler",
                "--scheduler",
                "discrete",
                "--flow-shift",
                "6.93",
                "--rng",
                "cuda",
                "--conditioning-cache-size",
                "0",
            ],
            cwd=binary.parent,
            env=env,
        )
        while not cancelled.is_set() and time.monotonic() < deadline:
            if self.process.poll() is not None:
                raise RuntimeError(
                    "The CUDA sd-server exited during startup. Check the studio log."
                )
            try:
                self.request("/v1/models")
                return
            except (URLError, TimeoutError):
                cancelled.wait(0.15)
        raise RuntimeError(
            "Generation cancelled"
            if cancelled.is_set()
            else "GGUF worker startup timed out"
        )

    def generate(self, settings, cancelled, deadline):
        started = time.perf_counter()
        tiling = bool(settings.get("vae_tiling"))
        payload = {
            "prompt": settings["prompt"],
            "seed": settings["seed"],
            "width": settings["width"],
            "height": settings["height"],
            "sample_params": {"sample_steps": settings["steps"]},
            "vae_tiling_params": {
                "enabled": tiling,
                "tile_size_w": DEFAULT_VAE_TILE_SIZE,
                "tile_size_h": DEFAULT_VAE_TILE_SIZE,
            },
            "output_format": "png",
        }
        if refs := references(settings):
            payload["ref_images"] = []
            for image in refs if isinstance(refs, list) else [refs]:
                output = io.BytesIO()
                image.save(output, format="PNG")
                payload["ref_images"].append(
                    base64.b64encode(output.getvalue()).decode()
                )
        path = self.request("/sdcpp/v1/img_gen", payload)["poll_url"]
        if not re.fullmatch(r"/sdcpp/v1/jobs/[a-zA-Z0-9_-]+", path):
            raise RuntimeError("The CUDA worker returned an invalid job ID.")
        while not cancelled.is_set() and time.monotonic() < deadline:
            result = self.request(path)
            if result["status"] == "completed":
                encoded = result["result"]["images"][0]["b64_json"]
                with Image.open(
                    io.BytesIO(base64.b64decode(encoded, validate=True))
                ) as data:
                    image = data.convert("RGB")
                if image.size != (settings["width"], settings["height"]):
                    raise RuntimeError(
                        "The CUDA worker returned an unexpected image size."
                    )
                return {
                    "phase": "completed",
                    "pixels": image.tobytes(),
                    "size": image.size,
                    "seconds": time.perf_counter() - started,
                    "recipe": {
                        **{
                            key: value
                            for key, value in settings.items()
                            if not key.startswith("_")
                        },
                        "backend": "gguf",
                        "model": MODEL_ID,
                        "revision": MODEL_REVISION,
                        "runtime_revision": GGUF_RUNTIME_REVISION,
                        "guidance_scale": 1.0,
                    },
                    "report": {
                        "backend": "gguf",
                        "runtime_revision": GGUF_RUNTIME_REVISION,
                    },
                }
            if result["status"] in ("failed", "cancelled"):
                raise RuntimeError(
                    "GGUF generation failed. Check the studio log for the CUDA worker error."
                )
            cancelled.wait(0.15)
        raise RuntimeError(
            "Generation cancelled"
            if cancelled.is_set()
            else "Generation exceeded the five-minute limit"
        )

    def close(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=5)
        self.process = self.url = None
