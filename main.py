#!/usr/bin/env python3
"""Publish the 5 December 2026 twelve-story front page.

The square artwork lives beside this entrypoint as image.jpg.
Each invocation writes those unchanged bytes to entry.png in the
folder selected by MAKEFUN_OUTPUT_DIR, or /output when unset.
"""
import os
import shutil


def publish_front_page() -> None:
    artwork = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.jpg")
    target_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_folder, exist_ok=True)
    shutil.copyfile(artwork, os.path.join(target_folder, "entry.png"))


if __name__ == "__main__":
    publish_front_page()
