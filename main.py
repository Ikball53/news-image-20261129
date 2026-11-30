"""Entry program for make.fun news-image-20261129.

Copies the bundled front-page image to the output directory.
Pure Python standard library only; writes identical bytes on every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise FileNotFoundError("bundled entry.png is missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    # Binary copy: the output is byte-for-byte the bundled image, so two
    # runs always produce identical bytes.
    with open(source, "rb") as src, open(destination, "wb") as dst:
        shutil.copyfileobj(src, dst, length=1024 * 1024)
    return 0


if __name__ == "__main__":
    sys.exit(main())
