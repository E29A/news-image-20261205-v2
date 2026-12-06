#!/usr/bin/env python3
"""Deliver the twelve-panel World News page dated 5 December 2026.

image.jpg beside this script holds the finished square page at
1024x1024. Running the script places those exact bytes at entry.png
inside the output directory named by MAKEFUN_OUTPUT_DIR, defaulting
to /output. Copying bytes keeps every run identical and needs no
network access.
"""
from pathlib import Path
import os


def deliver() -> None:
    source = Path(__file__).resolve().parent / "image.jpg"
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    payload = source.read_bytes()
    (destination_dir / "entry.png").write_bytes(payload)


if __name__ == "__main__":
    deliver()
