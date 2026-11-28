#!/usr/bin/env python3
"""Entrypoint for the Friday 27 November 2026 world-news image.

Copies entry.png (which sits beside this script) into the output directory
given by MAKEFUN_OUTPUT_DIR, or into this script's own directory when that
variable is not set. Standard library only.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    if os.path.abspath(SRC) == os.path.abspath(OUT):
        return 0
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
