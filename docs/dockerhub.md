# Hangry Labs Image Studio

**Publication status:** The replacement image requires a successful publishing workflow and a verified Docker Hub digest. The repository also documents local builds.

The studio runs FLUX.3 Image Klein locally on NVIDIA GPUs using GGUF Q4 or Nunchaku Lite NVFP4. The image downloads pinned model files into its persistent volume at first use. `latest` and `latest_tiny` point to the same image. Review the model terms before downloading. [Model terms](https://github.com/hangry-labs/flux3-image-klein-studio/tree/main/licenses/models) · [Source and benchmarks](https://github.com/hangry-labs/flux3-image-klein-studio)

Once the tag is available, you can prefetch the GGUF checkpoint and start the studio with the same cache volume.

```shell
docker run --rm -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest download --backend gguf
docker run --rm --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```
