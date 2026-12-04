#!/usr/bin/env python3
"""MakeFun entry: Sum up 3 December's world news in one image.

Writes the pre-rendered front-page image (assets/entry.png) to
/output/entry.png. Standard library only, no network, no clock, no
randomness: two runs write byte-identical output.

The image was drawn by the agent with Pillow (see tools/render.py);
this program only copies its bytes so the grader needs no imaging
library at all.
"""

import hashlib
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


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
