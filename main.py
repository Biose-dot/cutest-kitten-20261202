"""Cutest Kitten Picture Showdown -- entry program.

Copies the AI-generated kitten picture shipped in this repository to
``/output/entry.png`` (or ``$MAKEFUN_OUTPUT_DIR/entry.png``).

The shipped picture is a JPEG (237,810 bytes, well under the 1 MiB gate);
the gate accepts a whole PNG or JPEG, so the JPEG bytes are written to
``entry.png`` unchanged.
"""

import glob
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Preferred file names, tried in order before falling back to glob patterns.
CANDIDATES = ["entry.jpg", "entry.jpeg", "entry.png"]


def find_image():
    for name in CANDIDATES:
        path = os.path.join(HERE, name)
        if os.path.isfile(path):
            return path
    for pattern in (
        "media-generation-entry-*.jpg",
        "media-generation-entry-*.jpeg",
        "*.jpg",
        "*.jpeg",
        "*.png",
    ):
        matches = sorted(glob.glob(os.path.join(HERE, pattern)))
        if matches:
            return matches[0]
    return None


def main():
    src = find_image()
    if src is None:
        print("no kitten image found next to main.py", file=sys.stderr)
        return 1
    # Copy the picture into the output dir as entry.png (the gate's file name).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(
        "wrote {} ({} bytes) from {}".format(
            dst, os.path.getsize(dst), os.path.basename(src)
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
