# syntax=docker/dockerfile:1
# CUDA 12.6.3 runtime libraries from the upstream image for the same source revision.
FROM ghcr.io/leejet/stable-diffusion.cpp@sha256:a0abbc4340b1e52f73112b59b171eb57e0d284538dfbfa006741e521c7d400ac AS gguf-cuda-runtime
RUN mkdir -p /sd-runtime/lib \
    && cp -a /sd.cpp/bin/lib*.so* /sd.cpp/bin/sd-cli /sd-runtime/ \
    && cp -L /usr/local/cuda/lib64/libcudart.so.12 /usr/local/cuda/lib64/libcublas.so.12 \
      /usr/local/cuda/lib64/libcublasLt.so.12 /sd-runtime/lib/ \
    && nccl="$(ldconfig -p | awk '$1 == "libnccl.so.2" { print $NF; exit }')" \
    && cp -L "$nccl" /sd-runtime/lib/

FROM ubuntu:24.04@sha256:2cdbdced2e493da98397988c0b9d4da21e8d4e4294a9bda51ee17d2df95e246a AS gguf-assets
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential ca-certificates ccache cmake git libssl-dev ninja-build \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /sd.cpp
COPY --from=gguf-cuda-runtime /sd-runtime/ /sd-libs/
COPY tools/build_sd_server.sh /build_sd_server.sh
COPY tools/sd-server.CMakeLists.txt /sd-server.CMakeLists.txt
RUN --mount=type=cache,target=/root/.cache/ccache sh /build_sd_server.sh

FROM python:3.13-slim@sha256:2d44738ebf4ce5f63b9d9ea871e9c7cfdc0426f7b0c97cac915fd88ded1d86bb AS dependencies
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HF_HOME=/app/persistent/huggingface \
    XDG_CACHE_HOME=/app/persistent/cache \
    TORCH_HOME=/app/persistent/torch \
    HF_HUB_DISABLE_TELEMETRY=1 \
    DO_NOT_TRACK=1 \
    NVIDIA_VISIBLE_DEVICES=all \
    NVIDIA_DRIVER_CAPABILITIES=compute,utility \
    PYTHONPATH=/app/src
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt requirements.lock ./
COPY tools/prune_triton.py /build/prune_triton.py
# Install and prune in the same layer so the discarded wheel files are never shipped.
RUN --mount=type=cache,target=/root/.cache/pip python -m pip install -r requirements.lock \
    && python /build/prune_triton.py \
    && python -m pip check
# The Python CUDA runtime can build a small host-side driver launcher.
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev && rm -rf /var/lib/apt/lists/*
COPY requirements-ui.lock ./requirements-ui.lock
RUN --mount=type=cache,target=/root/.cache/pip python -m pip install -r requirements-ui.lock && python -m pip check
ENV TRITON_CACHE_DIR=/app/persistent/triton \
    PYTORCH_ALLOC_CONF=expandable_segments:True
FROM dependencies AS runtime-base
ARG VCS_REF=unknown
ARG BUILD_DATE=unknown
ARG IMAGE_VERSION=dev
ENV STUDIO_BUILD_ID=$VCS_REF STUDIO_BUILD_DATE=$BUILD_DATE STUDIO_IMAGE_VERSION=$IMAGE_VERSION
LABEL org.opencontainers.image.title="Hangry Labs Image Studio" \
      org.opencontainers.image.source="https://github.com/hangry-labs/flux3-image-klein-studio" \
      org.opencontainers.image.revision=$VCS_REF \
      org.opencontainers.image.created=$BUILD_DATE \
      org.opencontainers.image.version=$IMAGE_VERSION
COPY VERSION NOTICE README.md LICENSE* ./
COPY docs/README.*.md ./docs/
COPY src/ ./src/
COPY assets/ ./assets/
COPY tools/probe_agent_api.py tools/probe_queue.py tools/probe_refine.py ./tools/
COPY THIRD_PARTY.md ./THIRD_PARTY.md
COPY licenses/ ./licenses/
COPY tools/collect_runtime_licenses.py ./tools/collect_runtime_licenses.py
RUN python tools/collect_runtime_licenses.py --output /app/licenses/runtime
ENTRYPOINT ["python", "-m", "flux3_image_klein_studio.container_entrypoint"]
EXPOSE 7860
CMD ["serve", "--host", "0.0.0.0", "--output-dir", "/app/persistent/outputs/studio"]

FROM runtime-base AS source-assets
COPY tools/collect_runtime_sources.py tools/runtime_sources.toml ./tools/
COPY tools/debian-source-index.txt ./tools/debian-source-index.txt
RUN sed -i 's/Types: deb$/Types: deb deb-src/' /etc/apt/sources.list.d/debian.sources \
    && apt-get update \
    && python tools/collect_runtime_sources.py --supplement tools/debian-source-index.txt --output /app/runtime-sources \
    && rm -rf /var/lib/apt/lists/*

FROM runtime-base AS runtime
COPY --from=source-assets /app/runtime-sources /app/runtime-sources/
COPY --from=gguf-cuda-runtime /sd-runtime/ /opt/stable-diffusion-cpp/
COPY --from=gguf-assets /sd-runtime/ /opt/stable-diffusion-cpp/
COPY --from=gguf-assets /sd-notices/ /app/licenses/stable-diffusion-cpp/
COPY --from=gguf-cuda-runtime /usr/share/doc/libnccl2/copyright /app/licenses/stable-diffusion-cpp/NCCL.txt
RUN set -eu; \
    linked="$(LD_LIBRARY_PATH=/opt/stable-diffusion-cpp/lib ldd /opt/stable-diffusion-cpp/libggml-cuda.so)"; \
    missing="$(printf '%s\n' "$linked" | awk '/not found/ && $1 != "libcuda.so.1" { print $1 }')"; \
    test -z "$missing" || { printf 'Missing GGUF CUDA libraries: %s\n' "$missing"; exit 1; }
ENV STUDIO_SD_SERVER=/opt/stable-diffusion-cpp/sd-server

FROM runtime-base AS checks
RUN --mount=type=cache,target=/root/.cache/pip python -m pip install httpx==0.28.1
COPY tests/ ./tests/
COPY docs/ ./docs/
COPY tools/ ./tools/
RUN python -m unittest discover -s tests -v

FROM python:3.13-slim@sha256:2d44738ebf4ce5f63b9d9ea871e9c7cfdc0426f7b0c97cac915fd88ded1d86bb AS tooling
ENV PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR=/tmp/matplotlib
COPY requirements-tools.txt /tmp/requirements-tools.txt
RUN --mount=type=cache,target=/root/.cache/pip python -m pip install -r /tmp/requirements-tools.txt && python -m pip check
WORKDIR /work
ENTRYPOINT ["ruff"]

FROM checks AS test

FROM dependencies AS model-metadata
COPY src/flux3_image_klein_studio/model_catalog.py src/flux3_image_klein_studio/model_assets.py src/flux3_image_klein_studio/__init__.py ./src/flux3_image_klein_studio/
COPY tools/prefetch_models.py ./tools/prefetch_models.py

FROM model-metadata AS model-pins
RUN --network=none python tools/prefetch_models.py --output /model-pins.json

FROM scratch AS evidence
COPY --from=runtime /app/licenses /licenses/
COPY --from=runtime /app/LICENSE /LICENSE
COPY --from=runtime /app/NOTICE /NOTICE
COPY --from=source-assets /app/runtime-sources/manifest.json /source-manifest.json
COPY --from=model-pins /model-pins.json /model-pins.json

FROM runtime AS tiny
ENV STUDIO_DEFAULT_OFFLINE=0 STUDIO_IMAGE_FLAVOR=tiny
