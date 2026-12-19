"""Keep inference libraries while omitting CUDA developer and profiling tools."""

from importlib.metadata import distribution
from pathlib import Path
import shutil


def main():
    triton = distribution("triton")
    nvidia = Path(triton.locate_file("triton/backends/nvidia"))
    executables = ("ptxas", "ptxas-blackwell", "cuobjdump", "nvdisasm")
    for executable in executables:
        (nvidia / "bin" / executable).unlink()
    (nvidia / "bin").rmdir()
    for name in ("cupti", "cupti-blackwell"):
        shutil.rmtree(nvidia / "lib" / name)
    # The driver header is listed separately in CUDA Attachment A.
    for entry in (nvidia / "include").iterdir():
        if entry.name != "cuda.h":
            if entry.is_dir() and not entry.is_symlink():
                shutil.rmtree(entry)
            else:
                entry.unlink()
    cupti = distribution("nvidia-cuda-cupti")
    lib = Path(cupti.locate_file("nvidia/cu13/lib"))
    for helper in (
        "libcheckpoint.so",
        "libnvperf_host.so",
        "libnvperf_target.so",
        "libpcsamplingutil.so",
    ):
        (lib / helper).unlink()
    print("Removed CUDA developer tools, profiling helpers and compiler headers.")


if __name__ == "__main__":
    main()
