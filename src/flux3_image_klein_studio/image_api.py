"""A documented OpenAI Images subset with discoverable local extensions."""

import asyncio
import base64
from copy import deepcopy
from typing import Literal

from fastapi import HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.exception_handlers import (
    http_exception_handler,
    request_validation_exception_handler,
)
from fastapi.responses import JSONResponse
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    ValidationError,
    field_validator,
    model_validator,
)
from starlette.exceptions import HTTPException as StarletteHTTPException

from .generation_service import MODEL_ALIAS, MAX_BATCH, generate_images
from .presets import catalog, resolve_size
from .schemas import Generation
from .model_catalog import BACKENDS, Backend, checkpoint
from .transport import client_disconnected
from .reference_api import prepare_references, read_input
from .references import MAX_REQUEST_BYTES

CHECKPOINT_BACKENDS = {checkpoint(backend)[0]: backend for backend in BACKENDS}


class ImageRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    prompt: str = Field(min_length=1, max_length=4000)
    model: str = Field(
        default=MODEL_ALIAS,
        description="Use the Studio model alias or a pinned checkpoint repository ID.",
        json_schema_extra={"enum": [MODEL_ALIAS, *CHECKPOINT_BACKENDS]},
    )
    size: str | None = Field(
        default=None,
        description="Named resolution; discover dimensions at /v1/images/resolutions.",
        json_schema_extra={
            "enum": ["auto"]
            + [r["id"] for r in catalog()]
            + [r["size"] for r in catalog()]
        },
    )
    n: int = Field(default=1, ge=1, le=MAX_BATCH)
    response_format: Literal["b64_json"] = "b64_json"
    output_format: Literal["png", "webp", "jpeg"] = "png"
    quality: Literal["auto", "standard"] = "auto"
    stream: Literal[False] = False
    seed: int | None = Field(default=None, ge=0, le=2**53 - 1)
    save_gallery: bool = False
    backend: Backend | None = Field(
        default=None,
        description="GGUF Q4 or Nunchaku Lite NVFP4. Omit to use the checkpoint named in model or the saved Studio backend.",
    )
    vae_tiling: bool | None = Field(
        default=None,
        description="Override VAE tiling for this request. Omit to use the saved policy for the requested resolution.",
    )
    adapter: None = Field(
        default=None,
        deprecated=True,
        description="Legacy field. This FLUX.3 build supports the base model.",
    )

    @field_validator("prompt")
    @classmethod
    def nonblank(cls, value):
        return Generation.nonblank(value)

    @model_validator(mode="after")
    def select_checkpoint_backend(self):
        if backend := CHECKPOINT_BACKENDS.get(self.model):
            if self.backend is not None and self.backend != backend:
                raise ValueError(f"Checkpoint {self.model} requires backend {backend}")
            self.backend = backend
        return self

    @field_validator("adapter", mode="before")
    @classmethod
    def reject_adapter(cls, value):
        if value is not None:
            raise ValueError("FLUX.3 adapters are not available in this build")
        return value

    @field_validator("model")
    @classmethod
    def known_model(cls, value):
        if value != MODEL_ALIAS and value not in CHECKPOINT_BACKENDS:
            raise ValueError(f"Use model {MODEL_ALIAS}")
        return value

    @field_validator("size")
    @classmethod
    def known_size(cls, value):
        if value is not None:
            resolve_size(value)
        return value


class ImageURL(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    image_url: str = Field(max_length=MAX_REQUEST_BYTES)


class EditRequest(ImageRequest):
    zoom_region: None = Field(
        default=None,
        deprecated=True,
        description="Legacy field for the FLUX.2 zoom adapter.",
    )
    prompt: str = Field(
        min_length=1,
        max_length=4000,
        description="Describe what to change in the reference picture.",
    )
    image: str | None = Field(default=None, max_length=MAX_REQUEST_BYTES)
    images: list[ImageURL] | None = Field(default=None, min_length=1, max_length=4)
    reference_ids: list[str] | None = Field(default=None, min_length=1, max_length=4)
    reference_id: str | None = Field(default=None, pattern=r"^[a-f0-9]{32}$")
    source_job_id: str | None = Field(default=None, pattern=r"^[a-f0-9]{32}$")


async def image_response(images, output_format):
    metadata = [item[1] for item in images]
    data = await asyncio.to_thread(
        lambda: [
            {"b64_json": base64.b64encode(item[0]).decode("ascii")} for item in images
        ]
    )
    return {
        "created": metadata[0]["created"],
        "data": data,
        "size": f"{metadata[0]['width']}x{metadata[0]['height']}",
        "output_format": output_format,
        "studio": metadata[0]
        if len(metadata) == 1
        else {"count": len(metadata), "images": metadata},
    }


def error_response(status, message, param=None, headers=None):
    return JSONResponse(
        {
            "error": {
                "message": message,
                "type": "invalid_request_error" if status < 500 else "server_error",
                "param": param,
                "code": "queue_full" if status == 429 else str(status),
            }
        },
        status_code=status,
        headers=headers,
    )


def attach_image_api(app, jobs):
    original_openapi = app.openapi
    edit_properties = EditRequest.model_json_schema()["properties"]

    def openapi():
        schema = deepcopy(original_openapi())
        with jobs.lock:
            choices = jobs.resolutions.catalog()
            default = jobs.resolutions.default()
        edit = EditRequest.model_json_schema(
            ref_template="#/components/schemas/{model}"
        )
        schema["components"]["schemas"].update(edit.pop("$defs", {}))
        schema["components"]["schemas"]["EditRequest"] = edit
        field = schema["components"]["schemas"]["ImageRequest"]["properties"]["size"]
        field["enum"] = (
            ([None, "auto"] + [r["id"] for r in choices] + [r["size"] for r in choices])
            if choices
            else [None]
        )
        field["default"] = default
        schema["components"]["schemas"]["EditRequest"]["properties"]["size"] = dict(
            field
        )
        schema["paths"]["/v1/images/edits"]["post"]["requestBody"]["content"][
            "multipart/form-data"
        ]["schema"]["properties"]["size"] = dict(field)
        return schema

    app.openapi = openapi

    @app.exception_handler(RequestValidationError)
    async def validation_error(request, exc):
        if request.url.path.startswith("/v1/"):
            first = exc.errors()[0]
            return error_response(400, first["msg"], str(first["loc"][-1]))
        return await request_validation_exception_handler(request, exc)

    @app.exception_handler(StarletteHTTPException)
    async def http_error(request, exc):
        if request.url.path.startswith("/v1/"):
            return error_response(exc.status_code, str(exc.detail), headers=exc.headers)
        return await http_exception_handler(request, exc)

    def model_entry():
        return {"id": MODEL_ALIAS, "object": "model", "created": 0, "owned_by": "local"}

    @app.get("/v1/models")
    def models():
        return {"object": "list", "data": [model_entry()]}

    @app.get("/v1/models/{identifier:path}")
    def model(identifier: str):
        if identifier != MODEL_ALIAS and identifier not in CHECKPOINT_BACKENDS:
            raise HTTPException(404, "Model not found")
        return model_entry()

    @app.get("/v1/images/resolutions")
    def resolutions():
        with jobs.lock:
            return {
                "default": jobs.resolutions.default(),
                "data": jobs.resolutions.catalog(),
            }

    @app.get("/health/live")
    def live():
        return {"status": "alive"}

    @app.get("/health/ready")
    def ready():
        with jobs.lock:
            enabled = bool(jobs.resolutions.allowed())
            queue = jobs.queue_status()
            available = queue["accepting_requests"] and enabled
            return JSONResponse(
                {
                    "status": "ready"
                    if available
                    else "busy"
                    if enabled
                    else "disabled",
                    "accepting_requests": available,
                    "model": MODEL_ALIAS,
                    "model_state": jobs.model.snapshot()["state"],
                    "queue": queue,
                },
                status_code=200 if available else 503,
            )

    @app.post("/v1/images/generations")
    async def generate(options: ImageRequest, request: Request):
        images = await generate_images(
            jobs,
            options.prompt,
            resolve_size(options.size) if options.size not in (None, "auto") else None,
            seed=options.seed,
            output_format=options.output_format,
            save_gallery=options.save_gallery,
            disconnected=lambda: client_disconnected(request),
            count=options.n,
            backend=options.backend,
            vae_tiling=options.vae_tiling,
        )
        return await image_response(images, options.output_format)

    @app.post(
        "/v1/images/edits",
        openapi_extra={
            "requestBody": {
                "required": True,
                "content": {
                    "application/json": {
                        "schema": {"$ref": "#/components/schemas/EditRequest"}
                    },
                    "multipart/form-data": {
                        "schema": {
                            "type": "object",
                            "required": ["prompt"],
                            "anyOf": [
                                {"required": ["image"]},
                                {"required": ["image[]"]},
                                {"required": ["reference_id"]},
                                {"required": ["source_job_id"]},
                            ],
                            "properties": {
                                "image": {"type": "string", "format": "binary"},
                                "image[]": {
                                    "type": "array",
                                    "minItems": 1,
                                    "maxItems": 4,
                                    "items": {"type": "string", "format": "binary"},
                                },
                                **{
                                    name: field
                                    for name, field in edit_properties.items()
                                    if name
                                    not in {
                                        "image",
                                        "images",
                                        "reference_ids",
                                        "zoom_region",
                                    }
                                },
                            },
                        }
                    },
                },
            }
        },
    )
    async def edit(request: Request):
        values, upload = await read_input(request)
        try:
            options = EditRequest.model_validate(values)
        except ValidationError as exc:
            error = exc.errors()[0]
            param = ".".join(map(str, error["loc"])) or None
            return error_response(400, error["msg"], param)
        if options.image is not None and options.images is not None:
            raise HTTPException(400, "Send one reference image")
        image_data = upload if upload is not None else options.image
        if options.images is not None:
            if upload is not None:
                raise HTTPException(400, "Send one reference image")
            image_data = [item.image_url for item in options.images]
        if upload is not None and options.image is not None:
            raise HTTPException(400, "Send one reference image")
        identifiers, owned = await prepare_references(
            jobs,
            reference_ids=options.reference_ids,
            reference_id=options.reference_id,
            source_job_id=options.source_job_id,
            image_data=image_data,
        )
        try:
            images = await generate_images(
                jobs,
                options.prompt,
                resolve_size(options.size)
                if options.size not in (None, "auto")
                else None,
                seed=options.seed,
                output_format=options.output_format,
                save_gallery=options.save_gallery,
                count=options.n,
                backend=options.backend,
                vae_tiling=options.vae_tiling,
                disconnected=lambda: client_disconnected(request),
                **(
                    {"reference_id": identifiers[0]}
                    if len(identifiers) == 1
                    else {"reference_ids": identifiers}
                ),
            )
            return await image_response(images, options.output_format)
        finally:
            for identifier in owned:
                jobs.references.delete(identifier)
