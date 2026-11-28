#!/usr/bin/env python3
"""Entry point: copy the built front page to the output directory.

Reads entry.png from this program's own directory and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png). Standard
library only; deterministic; no network access.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
