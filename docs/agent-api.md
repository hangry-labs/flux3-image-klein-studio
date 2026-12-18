# Image generation API

`/openapi.json` describes the HTTP interface. Start with `/v1/models`, `/v1/images/resolutions`, and `/health/ready`. The model alias is `flux3-image-klein`. The `/v1/images/generations` endpoint accepts named resolutions and returns base64 images. `/v1/images/edits` accepts local references. The browser job API uses `/api/jobs` for submission, polling, cancellation and downloads.

HTTP generation accepts optional `backend` (`gguf` or `nvfp4`) and `vae_tiling` (boolean) parameters. Omitting them uses the saved System settings. Each job's recipe records the selected backend, checkpoint, revision and tile choice. Browser, HTTP and MCP requests share the same GPU queue and resolution policy.

MCP is served at `/mcp/`. Use `list_resolutions` to see enabled sizes. `generate_image` accepts a prompt, and `refine_image` accepts prepared local references and an edit instruction. Both accept the same optional backend and tiling choices as HTTP. See the live schemas for image data, output formats and gallery options.
