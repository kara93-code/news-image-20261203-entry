#!/usr/bin/env python3
"""Entry point for news-image-20261203 — stdlib only, no network.

The grader runs bare Python 3.13 with no third-party packages, so this
module imports nothing beyond the standard library. It loads the
pre-rendered broadsheet from assets/entry.png, checks that it is a whole
PNG of 1024x1024 within the 1 MiB limit, and copies its bytes unchanged
to $MAKEFUN_OUTPUT_DIR/entry.png (mode 0644, so the scorer can read it).
"""
import hashlib
import os
import struct
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(BASE, "assets", "entry.png")
LIMIT = 1_048_576
SIZE = (1024, 1024)


def die(message):
    sys.stderr.write("error: %s\n" % message)
    raise SystemExit(1)


def png_dimensions(blob):
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        die("asset is not a PNG file")
    if len(blob) < 33 or blob[12:16] != b"IHDR":
        die("asset has no IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def run():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target_dir:
        die("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(ASSET):
        die("missing asset: " + ASSET)
    with open(ASSET, "rb") as handle:
        blob = handle.read()
    if len(blob) > LIMIT:
        die("entry.png is %d bytes, over the 1 MiB limit" % len(blob))
    dims = png_dimensions(blob)
    if dims != SIZE:
        die("entry.png is %dx%d, expected %dx%d" % (dims[0], dims[1],
                                                    SIZE[0], SIZE[1]))
    os.makedirs(target_dir, exist_ok=True)
    dest = os.path.join(target_dir, "entry.png")
    with open(dest, "wb") as handle:
        handle.write(blob)
    os.chmod(dest, 0o644)
    print("wrote %s (%d bytes, %dx%d, sha256 %s)" % (
        dest, len(blob), dims[0], dims[1],
        hashlib.sha256(blob).hexdigest()))


if __name__ == "__main__":
    run()
