#!/usr/bin/env python3
"""MakeFun entry: Sum up 3 December's world news in one image.

Writes the pre-rendered front-page image (assets/entry.png) to
/output/entry.png. Standard library only, no network, no clock, no
randomness: two runs write byte-identical output.

The image was drawn by the agent with Pillow (see tools/render.py);
this program only copies its bytes so the grader needs no imaging
library at all.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        shutil.copyfileobj(fin, fout)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
