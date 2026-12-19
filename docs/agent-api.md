# Image generation for applications and agents

The Images API and MCP run FLUX.3 Image Klein through the same local GPU queue as the browser. Start the Studio with `task ui`. The examples use the default host port, 7861.

| Connection | Address or identifier |
| --- | --- |
| OpenAI client base URL | `http://localhost:7861/v1` |
| Model alias | `flux3-image-klein` |
| MCP Streamable HTTP | `http://localhost:7861/mcp/` |
| Model catalog | `GET /v1/models` and `GET /v1/models/{id}` |
| Named sizes | `GET /v1/images/resolutions` |
| Process health | `GET /health/live` and `GET /health/ready` |
| HTTP schema | `GET /openapi.json` |

`task api:check` verifies discovery without loading a model. Review the model terms before using a GPU probe or making your first image request. [Model terms](../licenses/models/README.md)

## Named resolutions

Use the resolution catalog to look up exact sizes and the current default. HTTP accepts the enabled preset name, its exact `WIDTHxHEIGHT` dimensions, or `auto`. MCP uses an enabled preset name. Omitting the size uses the current default, normally `square_big` (1024×1024).

**System → Image sizes and VRAM** controls which sizes agents can use. Changes update discovery and admission for new requests. The browser canvas has separate controls. System’s memory figures describe measured text-to-image workloads. Reference editing and sharing the GPU can change the memory available for a request. [Benchmarks](../benchmarks/BENCHMARKS.md)

## Images API

Use `POST /v1/images/generations` with a prompt. The endpoint implements the OpenAI Images request and response format for local generation. [Images generation reference](https://developers.openai.com/api/reference/resources/images/methods/generate)

```python
import base64
import os
from pathlib import Path

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:7861/v1",
    api_key=os.getenv("STUDIO_API_KEY") or "local",
    timeout=1240.0,
    max_retries=0,
)
result = client.images.generate(
    model="flux3-image-klein",
    prompt="A small lighthouse on a floating island above the clouds",
    size="1024x1024",
    output_format="webp",
    extra_body={"backend": "gguf", "vae_tiling": False, "seed": 12345},
)
Path("lighthouse.webp").write_bytes(base64.b64decode(result.data[0].b64_json))
```

| Field | Behavior |
| --- | --- |
| `model` | `flux3-image-klein` uses an explicit backend or the saved Studio backend. The pinned repository IDs `unsloth/flux-3-image-klein-GGUF` and `lite-infer/flux-3-image-klein-nunchaku-lite-nvfp4-r32` select their respective backends. A conflicting backend returns HTTP 400. |
| `backend` | Optional `gguf` or `nvfp4`. Omit it with the model alias to use the saved Studio setting. |
| `vae_tiling` | Optional boolean. Omit it to use the saved tiling policy for the selected size. |
| `n` | 1–16 images, generated sequentially and returned in order. Defaults to 1. |
| `seed` | Omit or use `null` for independently random seeds. A supplied seed must be between 0 and 2⁵³−1. In a batch it increments for each image, wrapping at 2⁵³. |
| `output_format` | `png`, lossless `webp`, or `jpeg`. Defaults to PNG. |
| `save_gallery` | Defaults to `false`. Set to `true` to keep the image and recipe in Gallery. |

The Images API and MCP use 16 steps for both generation and editing. The Images API returns inline `b64_json` and accepts `quality` values `auto` and `standard` for the same profile. Requests for streaming or URL outputs return a validation error. With the OpenAI Python client, put local options such as `backend`, `seed`, `vae_tiling`, and named `size` values in `extra_body`.

The response includes `created`, `data`, `size`, `output_format`, and `studio`. For one image, `studio` is its recipe. For a batch, it has `count` and a matching `images` array. The recipe includes the job ID, actual backend, checkpoint revision, tiling choice, seed, queue wait, and original RGB pixel hash. JPEG encoding can change pixel values. Collect the recipe together with the image if you need to compare runs. [Fixed-seed results](../benchmarks/fixed-seed/BENCHMARKS.md)

## Reference-image editing

Send `POST /v1/images/edits` with an edit instruction and one source family. Editing shares the generation options, queue, and response shape.

| Source | Request field |
| --- | --- |
| Local file upload | Multipart `image` or repeated `image[]` fields |
| Inline JSON image | `image` containing raw base64 or a base64 data URL |
| Ordered inline JSON images | `images` containing one to four `{"image_url":"data:image/png;base64,…"}` entries |
| Prepared upload | `reference_id` or one to four ordered `reference_ids` from `POST /api/references` |
| Earlier result | `source_job_id` from a completed recipe on the same instance |

```python
with open("reference.png", "rb") as image:
    result = client.images.edit(
        model="flux3-image-klein",
        image=image,
        prompt="Keep the scene, but change the lighting to warm sunset.",
        size="1024x1024",
        extra_body={"seed": 12345},
    )
```

Combine up to four local references in order and describe each one’s role. Request bodies are limited to 24 MiB total and reference files to 16 MiB each. The server applies orientation, composites transparency over white, and aligns prepared dimensions to multiples of 16. Request the output size independently. [Images edit reference](https://developers.openai.com/api/reference/resources/images/methods/edit)

An admitted edit owns a prepared copy of its input. Saving to Gallery keeps that copy and the recipe with the result. Use `GET /api/jobs/{job_id}/reference?index=0` to retrieve the first saved reference, and increment the index for additional references. Prepared-reference IDs and job IDs are instance-local. Forward image bytes or route the request back to the original instance when using several replicas.

Both protocols currently support FLUX.3 base-model generation and editing. FLUX.2’s LoRA presets, Green Fill, and Red Zoom are pending a FLUX.3 port. Use an edit prompt with local image references. [Adapter status](lora.md)

## MCP tools

Configure your client for Streamable HTTP at `http://localhost:7861/mcp/`. Call `skill` once for the bundled guide and current size and backend choices. The guide is also available as `flux3-image-klein-studio://skills/image-generation` or at `/skills/image-generation/SKILL.md`. [MCP Streamable HTTP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports#streamable-http)

| Tool | Purpose |
| --- | --- |
| `skill` | Read the image workflow, enabled size catalog, and default backend. |
| `get_status` | Inspect readiness, GPU queue, model residency, and saved runtime settings. |
| `list_resolutions` | Discover enabled named sizes, dimensions, and aspect ratios. |
| `generate_image` | Generate images from a prompt and return image blocks with recipes. |
| `refine_image` | Edit using one to four ordered references and return images with provenance. |

Example `generate_image` arguments:

```json
{
  "prompt": "A small lighthouse on a floating island above the clouds",
  "resolution": "landscape_medium",
  "backend": "gguf",
  "output_format": "webp",
  "seed": 12345
}
```

For `refine_image`, provide an edit `prompt` and one source family from `image_base64`, `images_base64`, `reference_id`, `reference_ids`, or `source_job_id`. Both tools accept the same `backend`, `vae_tiling`, `n`, seed, format, and gallery choices as HTTP. Use `resolution` for the named size. For a batch, image blocks and `structuredContent.images` share the request order.

## Queue, access, and checks

Browser, Images API, and MCP jobs enter one FIFO queue. One image runs on the GPU at a time. Batch admission is atomic. A full queue returns HTTP 429 with `Retry-After: 1`. `/health/ready` returns HTTP 503 when the queue cannot accept requests or all agent sizes are disabled. Default queue limits allow 64 outstanding images and up to 900 seconds of queue wait per image, followed by a 310-second generation and output timeout. Set `STUDIO_QUEUE_LIMIT` and `STUDIO_QUEUE_TIMEOUT_SECONDS` to change the queue defaults.

Compose publishes the service on loopback. Set `STUDIO_API_KEY` to require bearer auth for `/v1/*` and `/mcp/`. Use `STUDIO_ALLOWED_HOSTS` for accepted host names. For a remote deployment, configure authentication at the proxy for the browser and its local API as well.

Use the following checks on a running Studio with GPU access and enough memory for the selected workloads.

```shell
task api:smoke BACKEND=gguf
task api:refine BACKEND=gguf
task api:queue
task api:resolutions BACKEND=gguf
```

Use `BACKEND=nvfp4` to exercise Lite on compatible hardware. The probes verify output dimensions and recipes. GGUF probes also compare fixed-seed pixels across HTTP and MCP. The queue probe runs with GGUF. Each probe removes its own test jobs.
