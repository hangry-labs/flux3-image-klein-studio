# Hangry Labs Image Studio · Documentación

<p align="center"><a href="../README.md">English</a> · <a href="../nb/README.md">Norsk bokmål</a> · <a href="../pl/README.md">Polski</a> · <a href="../ja/README.md">日本語</a> · <a href="../zh/README.md">简体中文</a> · <strong>Español</strong></p>

Esta guía cubre las tareas habituales. Los detalles de la API, las mediciones y la publicación se explican en las guías en inglés.

[Resumen del proyecto](../../README.es.md) · [Guía de Docker Hub](../dockerhub.es.md)

## Generación y edición

Empieza con 1024×1024 y cuatro pasos. Describe el sujeto, el entorno y la iluminación.

Sube una imagen de referencia o envía un resultado a edición. Describe el cambio, compara el resultado con la referencia y úsalo como punto de partida para otra edición.

Activa el guardado en la galería antes de generar para conservar la imagen y sus parámetros. Las vistas previas sin guardar son temporales. Puedes descargar PNG, WebP sin pérdida o JPEG.

Elige el motor y el tiempo de inactividad del modelo en Sistema. La división en mosaicos de la VAE está desactivada de forma predeterminada. Puedes activarla para todos los trabajos o para resoluciones concretas. Reduce el uso de VRAM y puede cambiar los colores.

## Archivos y memoria

Al sustituir el contenedor, conserva el volumen `flux3_image_klein_studio_data` montado en `/app/persistent`. Conserva los archivos de los modelos y los ajustes. Con `docker run`, también guarda las imágenes de la galería. Compose escribe los resultados en la carpeta local `outputs/`.

## Aplicaciones y agentes

La API de imágenes está en `/v1` y usa el nombre de modelo `flux3-image-klein`. MCP está en `/mcp/`. El navegador y las API comparten la cola de la GPU. [Integración HTTP y MCP](../agent-api.md)

## Documentación técnica en inglés

- [Studio en el navegador](../studio.md)
- [Integración HTTP y MCP](../agent-api.md)
- [Pruebas de rendimiento](../benchmarks.md)
- [Versiones del contenedor](../RELEASING.md)

## Condiciones y licencias

La generación se realiza localmente. El código de Studio tiene licencia Apache-2.0. Los modelos y los componentes de terceros tienen sus propias condiciones. [Condiciones del modelo](../../licenses/models/README.md) · [Avisos de terceros](../../THIRD_PARTY.md)
