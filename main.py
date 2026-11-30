"""Cutest Cat Picture Showdown — entry program.

Writes the single AI-generated cat picture (cat.png, shipped in this
repository) to /output/entry.png, the path the competition gate checks.

The picture: a tiny cream-and-ginger kitten with huge amber eyes,
mid-yawn with one little paw raised, wedged snugly in a small open
cardboard box in warm golden window light. One clear subject, no text,
no watermark.
"""

import os
import struct

IMAGE_NAME = "cat.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_dimensions(data):
    # PNG signature (8 bytes) then IHDR chunk: length, type, width, height.
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit("cat.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_NAME)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("cat.png is not a valid PNG file")

    # Enforce the competition gate locally before writing anything.
    if len(data) > MAX_BYTES:
        raise SystemExit("cat.png is %d bytes, over the 1 MiB gate" % len(data))
    width, height = png_dimensions(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(
            "cat.png is %dx%d, over the 1024x1024 gate" % (width, height)
        )

    with open(dst, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)

    # Verify the written file round-trips byte-identical.
    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("entry.png does not match cat.png after writing")

    print("wrote %s (%d bytes, %dx%d)" % (dst, len(data), width, height))


if __name__ == "__main__":
    main()
