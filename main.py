#!/usr/bin/env python3
"""news-image-20261204 entrypoint (Python 3.13, standard library only).

Copies the rendered front page (entry.png, drawn by gen.py with Pillow at
build time and shipped in this repository) to the grader's output
directory as entry.png. The gate takes a whole PNG of at most 1 MiB and
1024 by 1024 pixels; this program copies it unchanged either way, and
names on stderr each limit entry.png is past, so a local run shows it
before you submit.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG's IHDR, or None when it is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    return (w, h)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    dims = png_size(DST)
    problems = []
    if size > MAX_BYTES:
        problems.append("picture cap: entry.png is %d bytes (max %d)"
                        % (size, MAX_BYTES))
    if dims is None:
        problems.append("picture: entry.png is not a PNG whose size can "
                        "be read (by its first bytes, whatever its name "
                        "says)")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append("picture cap: entry.png is %dx%d pixels (max "
                        "%dx%d)" % (dims[0], dims[1], MAX_SIDE, MAX_SIDE))
    for line in problems:
        print("main.py: " + line, file=sys.stderr)
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
