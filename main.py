#!/usr/bin/env python3
"""THE WORLD — 26 November 2026: entry program for make.fun news-image-20261126.

The repository holds the finished one-page image beside this file
(entry.png, 1024x1024). This program copies it, byte for byte, to the
grader's output directory.

Standard library only. No network. Deterministic: the same bytes come out
on every run.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT / "entry.png")


if __name__ == "__main__":
    main()
