#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203.

Copies the committed broadsheet image (entry.png, in this repository)
to the output directory the grader provides, so the judge sees exactly
the image this repository holds.

Standard library only. No network, no randomness, no timestamps:
the same bytes are written on every run.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
TARGET_NAME = "entry.png"

# A PNG file starts with these eight bytes.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# Gate limits from the competition rules.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_round_trip(source, target):
    """Confirm the copied file is byte-identical to the committed image.

    Reads both files back and compares every byte, so a truncated or
    altered copy can never pass silently. Returns True on a match.
    """
    try:
        with open(source, "rb") as fh:
            wanted = fh.read()
        with open(target, "rb") as fh:
            got = fh.read()
    except OSError as exc:
        print("could not re-read files for verification: %s" % exc,
              file=sys.stderr)
        return False
    if got != wanted:
        print("copy mismatch: %d bytes written, %d expected"
              % (len(got), len(wanted)), file=sys.stderr)
        return False
    return True


def repo_dir():
    """Directory holding this program (the repository root at grade time)."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Where the grader wants the image; /output when unset."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def read_png_header(path):
    """Return (width, height) from a PNG's IHDR chunk, or None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    source = os.path.join(repo_dir(), SOURCE_NAME)
    target_dir = output_dir()
    target = os.path.join(target_dir, TARGET_NAME)

    if not os.path.isfile(source):
        print("missing committed image: %s" % source, file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print("image too large: %d bytes (cap %d)" % (size, MAX_BYTES),
              file=sys.stderr)
        return 1

    dims = read_png_header(source)
    if dims is None:
        print("image is not a valid PNG", file=sys.stderr)
        return 1
    width, height = dims
    if width > MAX_SIDE or height > MAX_SIDE:
        print("image too big: %dx%d (cap %dx%d)"
              % (width, height, MAX_SIDE, MAX_SIDE), file=sys.stderr)
        return 1

    os.makedirs(target_dir, exist_ok=True)
    shutil.copyfile(source, target)
    if not check_round_trip(source, target):
        return 1

    print("wrote %s (%dx%d, %d bytes)" % (target, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
