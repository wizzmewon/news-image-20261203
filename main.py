#!/usr/bin/env python3
"""MakeFun entry v4: Sum up 3 December's world news in one image.

Writes the pre-rendered flowing front-page image (assets/entry.png) to
/output/entry.png. Standard library only, no network, no clock, no
randomness: two runs write byte-identical output.

v4 keeps the v3 flowing, non-boxy layout (31 verified stories, pill
stats, oval world map, 18-story ALSO list, ribbon timeline) but its
13 headline scenes are now detailed, realistic-style ORIGINAL
illustrations (see tools/scenes.py): layered skies, skylines, smoke,
water, crowds and shading drawn with Pillow — no photos, no flat
icons. This program only copies the image's bytes so the grader
needs no imaging library at all.
"""

import hashlib
import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def png_dimensions(data):
    """Read width/height from the PNG IHDR chunk (stdlib only)."""
    if len(data) < 33 or data[:8] != PNG_MAGIC or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    if not os.path.isfile(src):
        print(f"missing source image: {src}", file=sys.stderr)
        return 1
    with open(src, "rb") as fin:
        data = fin.read()
    if len(data) > MAX_BYTES:
        print(f"source image too large: {len(data)} bytes", file=sys.stderr)
        return 1
    if not data.startswith(PNG_MAGIC):
        print("source image is not a PNG", file=sys.stderr)
        return 1
    dims = png_dimensions(data)
    if dims != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"source image has wrong dimensions: {dims}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fout:
        fout.write(data)
    os.chmod(dst, 0o644)
    with open(dst, "rb") as fin:
        written = fin.read()
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        print("written image does not match source", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
