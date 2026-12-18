# FLUX.3 Image Klein Studio

**Publication status:** Development source. Use the local build commands in the repository while registry setup is in progress.

The studio provides local NVIDIA GPU image generation, using GGUF Q4 by default and Nunchaku Lite NVFP4 as an option. The image downloads pinned model files into its persistent cache at first use. `latest` and `latest_tiny` point to the same image. See the [repository](https://github.com/hangry-labs/flux3-image-klein-studio) for source, documentation and benchmarks.

Once the tag is available, you can prefetch the GGUF checkpoint and start the studio with the same cache volume.

```shell
docker run --rm -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest download --backend gguf
docker run --rm --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```
