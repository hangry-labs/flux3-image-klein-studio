<p align="center"><img src="https://raw.githubusercontent.com/hangry-labs/flux3-image-klein-studio/main/assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

# Hangry Labs Image Studio

<p align="center"><a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.md">English</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.nb.md">Norsk bokmål</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.pl.md">Polski</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.ja.md">日本語</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.zh.md">简体中文</a> · <strong>Español</strong></p>

Genera y edita imágenes localmente con FLUX.3 Image Klein. Usa Studio en el navegador, la API de imágenes compatible con OpenAI o MCP.

## Inicio rápido

Necesitas Docker con acceso a una GPU NVIDIA. Ambos motores se probaron en una RTX 5070 Ti con 16 GiB de VRAM. GGUF Q4 es el predeterminado. Nunchaku Lite NVFP4 requiere un entorno Blackwell compatible.

Cuando la etiqueta `latest` esté disponible en Docker Hub, inicia Studio con este comando. [Etiquetas de Docker Hub](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags) · [Compilar desde el código fuente](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/README.md#build-from-source)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```

Abre **http://localhost:7861/es**. Consulta las condiciones del modelo antes de generar por primera vez. El primer uso de cada motor descarga al volumen persistente la versión fijada de sus archivos. `latest` y `latest_tiny` apuntan a la misma imagen del contenedor. [Condiciones del modelo](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md)

## Generación y edición

Empieza con 1024×1024 y cuatro pasos. Describe el sujeto, el entorno y la iluminación. Sube una imagen de referencia o envía un resultado a edición. Describe el cambio, compara el resultado con la referencia y úsalo como punto de partida para otra edición.

Activa el guardado en la galería antes de generar para conservar la imagen y sus parámetros. Las vistas previas sin guardar son temporales. Puedes descargar PNG, WebP sin pérdida o JPEG. Elige el motor y el tiempo de inactividad del modelo en Sistema. La división en mosaicos de la VAE está desactivada de forma predeterminada. Puedes activarla para todos los trabajos o para resoluciones concretas. Reduce el uso de VRAM y puede cambiar los colores.

## Archivos y memoria

Al sustituir el contenedor, conserva el volumen `flux3_image_klein_studio_data` montado en `/app/persistent`. Conserva los archivos de los modelos y los ajustes. Con `docker run`, también guarda las imágenes de la galería. Compose escribe los resultados en la carpeta local `outputs/`.

## Aplicaciones y agentes

La API de imágenes está en `/v1` y usa el nombre de modelo `flux3-image-klein`. MCP está en `/mcp/`. El navegador y las API comparten la cola de la GPU. [Integración HTTP y MCP](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/agent-api.md)

## Condiciones y licencias

La generación se realiza localmente. El código de Studio tiene licencia Apache-2.0. Los modelos y los componentes de terceros tienen sus propias condiciones. [Condiciones del modelo](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md) · [Avisos de terceros](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/THIRD_PARTY.md)

[Resumen del proyecto](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/README.es.md) · [Guía breve de uso](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/es/README.md) · [Pruebas de rendimiento](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/benchmarks/BENCHMARKS.md) · [Versiones del contenedor](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/RELEASING.md)
