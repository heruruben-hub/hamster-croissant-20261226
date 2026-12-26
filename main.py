#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Copies the bundled wordless entry image to the output path
(default /output/entry.png, or the first CLI argument).
Standard library only.
"""

import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEFAULT_OUTPUT = Path("/output/entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576  # 1 MiB gate


def validate_png(path: Path) -> None:
    """Check the bundled image really is a 1024x1024 PNG within the gate."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    # IHDR is the first chunk: 8-byte signature, 4-byte length, b"IHDR",
    # then width and height as big-endian uint32.
    if data[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"{path} is {width}x{height}, expected 1024x1024")


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    validate_png(SOURCE)
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, output)
    validate_png(output)
    print(f"wrote {output} ({output.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
