#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the pre-rendered one-frame picture (entry.png, committed beside
this script) to the output directory. Stdlib only: the grading
environment has no Pillow, so the picture ships pre-rendered and this
program copies its bytes verbatim.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "output.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_picture(data):
    """Self-check: a real PNG, square 1024x1024, non-trivial size."""
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry.png is not a PNG")
    if len(data) < 100_000:
        raise ValueError("entry.png is suspiciously small")
    # IHDR width/height are big-endian uint32 at bytes 16..24.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    width, height = check_picture(data)
    out = output_path()
    with open(out, "wb") as fh:
        fh.write(data)
    os.chmod(out, 0o644)
    # Read back what the grader will see and verify it byte for byte.
    with open(out, "rb") as fh:
        written = fh.read()
    if written != data:
        raise IOError("output does not match entry.png")
    print(f"wrote {out} ({len(data)} bytes, {width}x{height} PNG)")
    print("one frame: cat on keyboard, paw planted, denying paw raised,")
    print("gibberish glowing on the screen behind it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
