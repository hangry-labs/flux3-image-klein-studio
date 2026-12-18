# Validation

Run `task validate` for source style, release metadata, browser localization and archived benchmark checks. `task docker:test-build` runs the CPU service and queue tests in Docker. Use `task generate BACKEND=gguf` or `task generate BACKEND=nvfp4` for a real GPU check with the selected assets and runtime.

Historical latency and VRAM measurements are documented separately. [Benchmark methodology](../benchmarks/README.md)
