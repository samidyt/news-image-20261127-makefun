#!/usr/bin/env python3
"""news-image-20261127 entry runner.

Copies the pre-built entry image (entry.png, 1024x1024) to
$MAKEFUN_OUTPUT_DIR (default /output), validating the PNG first.

Python 3.13, standard library only. No network, no randomness.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1 * 1024 * 1024  # 1 MiB


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_png_dimensions(data: bytes) -> tuple[int, int]:
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        fail("entry.png is not a valid PNG (bad signature)")
    if data[12:16] != b"IHDR":
        fail("entry.png is not a valid PNG (missing IHDR chunk)")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        fail(f"entry.png not found next to main.py ({source})")

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    width, height = read_png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(
            f"entry.png is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    # Verify the copy landed intact: same size and same bytes.
    copied = destination.read_bytes()
    if len(copied) != len(data):
        fail(
            f"copy size mismatch: wrote {len(copied)} bytes, "
            f"source is {len(data)} bytes"
        )
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        fail("copy checksum mismatch: output bytes differ from entry.png")

    digest = hashlib.sha256(data).hexdigest()
    print(f"copied entry.png ({width}x{height}, {len(data)} bytes, sha256 {digest})")
    print(f"output: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
