# Build and release workflow

The GitHub Actions workflow runs CPU checks on pull requests. Pushes to `main` on the canonical repository build and publish the on-demand Linux image to Docker Hub as `latest` and `latest_tiny`. Pushes of stable `vX.Y` or `vX.Y.Z` source tags publish the matching versioned aliases. The workflow uses the `DOCKER_USERNAME` and `DOCKER_TOKEN` repository secrets.

Both tags for a build point to the same OCI index. Images download the selected model into the persistent volume at first use. `task model:download` seeds that volume ahead of time. [Model terms](../licenses/models/README.md) · [Third-party inventory](../THIRD_PARTY.md)

`VERSION` and the application version share the same value. The first promotion takes `1.0.0-snapshot` to the source tag `v1.0.0`, then starts `1.1.0-snapshot`. `task release:dry-run` previews both transitions. Run `task release` from a clean `main` that matches `origin/main`. It creates the annotated source tag and pushes it with the next snapshot atomically. The tag build publishes `v1.0.0` and `v1.0.0_tiny` to Docker Hub.

CI checks stable tags for collisions, verifies the published index digest, and retains the release plan, verified digests, runtime notices, dependency source manifest, and model pins. `task docker:evidence` exports the notices and manifests locally. `task validate` and `task docker:test-build` run the local source and container checks.
