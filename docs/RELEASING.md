# Build and release workflow

The GitHub Actions workflow runs CPU checks on pull requests. Pushes to `main` on the canonical repository build and publish the on-demand Linux image to Docker Hub as `latest` and `latest_tiny`. Pushes of stable `vX.Y` or `vX.Y.Z` source tags publish the matching versioned aliases. The workflow uses the `DOCKER_USERNAME` and `DOCKER_TOKEN` repository secrets.

Both tags for a build point to the same OCI index. Public images download the selected model into the runtime cache at first use. `task docker:build:full` builds a local image with prefetched checkpoints. Their distribution terms are documented in the [third-party inventory](../THIRD_PARTY.md).

`VERSION` and the application version share the same value. The first promotion takes `0.1.0-snapshot` to the source and image tag `v0.1.0`, then starts `0.2.0-snapshot`. `task release:dry-run` previews both transitions. `task release` promotes the version, creates an annotated source tag, and pushes the release tag and next snapshot atomically.

CI checks stable tags for collisions, verifies the published index digest, and retains the release plan, verified digests, runtime notices, dependency source manifest, and model pins. `task docker:evidence` exports the notices and manifests locally. `task validate` and `task docker:test-build` run the local source and container checks.
