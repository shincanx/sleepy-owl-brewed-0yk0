"""Sleepy owl barista entry: write the picture to the output directory.

The image lives beside this file in the repository as owl.png; the program
copies its exact bytes to entry.png inside $MAKEFUN_OUTPUT_DIR.
"""

import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "owl.png"
    data = source.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("owl.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"owl.png is {len(data)} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    # PNG IHDR: width and height are big-endian uint32 at bytes 16..24.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"owl.png is {width}x{height}, over the 1024 gate", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.read_bytes() != data:
        print("entry.png does not match owl.png byte for byte", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
