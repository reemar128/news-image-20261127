"""Entrypoint for the news-image-20261127 v2 entry.

Friday 27 November 2026 — the world in one day, 40 stories.
Builds entry.png (deterministic) from the fresh drawing code in build_image.py.
Run:  python3 main.py
"""
import build_image

if __name__ == "__main__":
    build_image.build()
