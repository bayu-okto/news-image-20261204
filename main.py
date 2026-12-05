#!/usr/bin/env python3
"""news-image-20261204 entrypoint (Python 3.13, standard library only).

The entry is the front page in entry.png beside this file: it is copied,
unchanged, to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when set,
for local runs). Before copying, the picture is checked against the gate's
limits -- at most 1 MiB and at most 1024 by 1024 pixels, a whole PNG -- and
any limit it is past is reported on stderr, so a local run shows it before
you submit. The copy itself is byte for byte, so repeated runs write the
same bytes.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def picture_size(path):
    """(width, height) of a PNG from its IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 29 or head[:8] != PNG_SIGNATURE:
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def refusals(path):
    """Gate limits the picture at path is past, one line each; none if fine."""
    found = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        found.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})"
        )
    dims = picture_size(path)
    if dims is None:
        found.append(
            "picture: entry.png is not a PNG whose size can be read "
            "(by its first bytes, whatever its name says)"
        )
    else:
        width, height = dims
        if width > MAX_WIDTH or height > MAX_HEIGHT:
            found.append(
                f"picture cap: entry.png is {width}x{height} pixels "
                f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
            )
        elif width < 1 or height < 1:
            found.append(
                f"picture cap: entry.png is {width}x{height} pixels (min 1x1)"
            )
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    problems = refusals(source)
    if problems:
        size = os.path.getsize(source)
        dims = picture_size(source)
        facts = f"{size:,} bytes" + (
            f", {dims[0]}x{dims[1]} pixels" if dims else ""
        )
        print(
            f"main.py: copied entry.png ({facts}), but the gate refuses it "
            f"({len(problems)} reason{'s' if len(problems) != 1 else ''}):",
            file=sys.stderr,
        )
        for line in problems:
            print(f"  {line}", file=sys.stderr)

    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
