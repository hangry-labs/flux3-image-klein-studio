# Model terms and attribution

Review the [FLUX Kommunity License](FLUX-Kommunity-License.md) before downloading or running the FLUX.3 Image Klein model. Black Forest Labs grants model rights directly to the user. Its commercial-output exception applies to qualifying users and has separate conditions for output review or filtering and AI disclosures. [Official model license and distribution terms](https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md)

The public Docker image fetches assets from their pinned upstream repositories into the persistent volume. A first generation or the explicit `download` command starts that download. Reusing the volume keeps the model cache available between launches.

| Component | Terms and attribution |
| --- | --- |
| Unsloth GGUF transformer | [FLUX Kommunity License](FLUX-Kommunity-License.md) · [Unsloth quantization and BFL notice](Unsloth-NOTICE.md) |
| Lite checkpoint and VAE | [FLUX Kommunity License](FLUX-Kommunity-License.md) · [BFL notice](Lite-NOTICE.md) · [Lite quantization and provenance](Lite-MODIFICATIONS.md) |
| Qwen text encoder | [Apache-2.0](Qwen-Apache-2.0.txt) |
| Optional Nunchaku Lite kernel | [Upstream license and credits](https://huggingface.co/kernels/rootonchair/nunchaku-lite-kernels#license-and-credits) |
