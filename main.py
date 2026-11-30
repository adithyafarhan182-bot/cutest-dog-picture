"""Cutest Dog Picture Showdown entry.

Writes the entry image to /output/entry.png: an original AI-generated
portrait of a golden retriever puppy on its first snowy day, wearing a
tiny red knitted scarf, snowflakes on its nose, looking straight at the
camera. One clear subject, warm golden-hour light, nothing distracting.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(path: str) -> tuple[int, int]:
    """Return (width, height) of a PNG, failing loudly on anything else."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry is not a PNG")
    if head[12:16] != b"IHDR":
        sys.exit("entry PNG has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit(f"entry is {width}x{height}, over the {MAX_SIDE} cap")
    return width, height


def main() -> None:
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    size = os.path.getsize(DEST)
    if size > MAX_BYTES:
        sys.exit(f"entry is {size} bytes, over the {MAX_BYTES} cap")
    width, height = check_png(DEST)
    print(f"wrote {DEST} ({size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
