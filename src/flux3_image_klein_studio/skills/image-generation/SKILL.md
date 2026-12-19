---
name: flux3-image-generation
description: Generate or refine images in the local Hangry Labs Image Studio.
---

Use `list_resolutions` to choose an enabled named output size. Use `generate_image` with a detailed scene prompt or `refine_image` with local reference images and an edit instruction. Use one to four ordered sources for the base-model editing flow. The studio schedules images on one GPU queue.

Omit `backend` and `vae_tiling` to use the saved Studio backend and its policy for the chosen size. Use `backend: "gguf"` or `backend: "nvfp4"` when a request calls for a specific runtime. VAE tiling can change colors, so use `vae_tiling: false` when color preservation matters. Read `get_status` for current defaults.

Both tools generate with 16 steps. They support `n` from 1 to 16 and return inline images in request order. An omitted seed chooses a random seed per image. A supplied seed increments across the batch. Use returned recipes to compare requests. The recipe records the backend, checkpoint, and tiling choice. Keep gallery storage off unless the user wants to retain the result. Reference and job IDs are local to their Studio instance.
