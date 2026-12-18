---
name: flux3-image-generation
description: Generate or refine images in the local FLUX.3 Image Klein Studio.
---

Use `list_resolutions` to choose an enabled named output size. Use `generate_image` with a detailed scene prompt or `refine_image` with local reference images and an edit instruction. Use one to four ordered sources for the base-model editing flow. The studio schedules images on one GPU queue.

Use seeds and returned recipes to compare settings across requests. The runtime and tile mode are part of the recipe. Keep gallery storage off unless the user wants to retain the result. Reference and job IDs are local to their studio instance.
