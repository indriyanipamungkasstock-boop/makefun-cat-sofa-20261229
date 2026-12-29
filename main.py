"""Entry for make.fun: One Image — The Cat Who Definitely Didn't Touch the Sofa.

The entry image (assets/cat-sofa.png) shows an orange tabby sitting beside a
beige sofa it swears it never touched: wide innocent eyes, paws neatly
together, while the cushion next to it is shredded open with stuffing spilling
out, orange fur tufts everywhere, and a cushion toppled on the rug.

This program copies that image to /output/entry.png, the single artifact the
gate checks (PNG, 1024x1024, at most 1 MiB).
"""

import os
import shutil
import struct
import sys

# Gate limits from RULES.txt: whole PNG or JPEG, at most 1 MiB, 1024x1024.
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate_png(path: str) -> None:
    """Check the output is a whole PNG of the expected size and within budget."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        raise ValueError("output is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"output is {size} bytes, over the {MAX_BYTES} byte limit")

# The grader runs: python3 -P -s /bot/main.py, so resolve paths from this file.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "assets", "cat-sofa.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    try:
        validate_png(OUTPUT)
    except ValueError as exc:
        print(f"invalid output: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({os.path.getsize(OUTPUT)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
