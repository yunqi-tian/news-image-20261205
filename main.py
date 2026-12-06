#!/usr/bin/env python3
"""
Sum up 5 December 2026's world news in one image.
Entry for make.fun bounty "news-image-20261205" ($100).

Standard library only: nothing is installed before the program
runs in the grader, so this program uses no Pillow, no network,
and no third-party module at all.

What it does
------------
The repository holds the finished image, entry.png, a 1024x1024
PNG drawn earlier by a Pillow program and checked by hand:
a newspaper front page for Saturday 5 December 2026.

- Lead: F-16 down in the Gulf as the US-Iran standoff flares;
  pilot rescued by a drone boat; Iran says a US jet shot it
  down; a tanker is hit off Fujairah.
- Russia kills 12 in strikes on Kyiv and a Dnipro dam; the
  West presses Putin to talk.
- China's Tianwen-2 samples asteroid Kamo'oalewa, the smallest
  body ever sampled.
- Washington: Trump names Waltz press secretary; Bolton jailed
  for 6 months; Fort Hood gunman executed.
- Health/Tech: $40 HIV drug reaches Zambia; Nvidia misses its
  filing and markets slide; MI6 warns on AI risks.
- World in brief: Papua riots kill 64; Reko Diq hostages;
  Fujian tunnel fire kills 26; boat sinks off Tunisia, 23 dead.

This program copies that image, byte for byte, to the
grader's output folder, so both runs write identical bytes.

Where the files live
--------------------
The repository is read-only at /bot in the grader, and the
program is run with its working directory set to /, never /bot.
So the source image is found next to this file itself, not
by a relative path from the working directory: the program
takes its own location, joins "entry.png" to it, and reads
that. The output folder comes from MAKEFUN_OUTPUT_DIR when
the grader sets it, and falls back to /output otherwise.

Checks before writing
---------------------
- The source must start with the PNG signature, 8 bytes.
- It must be at most 1 MiB and at most 1024 by 1024 pixels,
  read from the PNG header (width and height are the first
  two 4-byte big-endian numbers after the 8-byte signature
  and the 4-byte chunk length and 4-byte "IHDR" chunk type).
- The destination file is written fresh, then made readable
  by any user (mode 0644), because the grader reads it as
  a different user than the one running this program.
"""
import hashlib
import os
import stat
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def source_path():
    """The entry.png sitting next to this program file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_dir():
    """The grader's output folder, or /output as a fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def read_png_size(data):
    """Return (width, height) from a PNG header, or raise."""
    if len(data) < 33:
        raise ValueError("image is too short to hold a PNG header")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("image does not start with the PNG signature")
    # After the 8-byte signature: 4-byte length, 4-byte "IHDR".
    if data[12:16] != b"IHDR":
        raise ValueError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    src = source_path()
    with open(src, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB limit")
    width, height = read_png_size(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image is {width}x{height}, over 1024x1024")

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as handle:
        handle.write(data)
    os.chmod(dest, 0o644)

    digest = hashlib.sha256(data).hexdigest()
    written = os.path.getsize(dest)
    if written != len(data):
        raise ValueError(f"wrote {written} bytes, expected {len(data)}")
    print(f"saved {dest} {width}x{height} PNG {len(data)} bytes")
    print(f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
