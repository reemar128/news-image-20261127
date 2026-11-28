"""Entrypoint for the news-image-20261127 v2 entry.

Friday 27 November 2026 — the world in one day, 40 stories.
The image beside this file (entry.png) was drawn by build_image.py;
this program is standard library only and copies it to the output
directory, as the competition's starter does.
Run:  python3 main.py
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
    os.path.abspath(__file__)
)
OUT = os.path.join(OUT_DIR, "entry.png")

if __name__ == "__main__":
    if os.path.abspath(SRC) != os.path.abspath(OUT):
        shutil.copyfile(SRC, OUT)
    print(f"copied {SRC} -> {OUT}")
