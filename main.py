#!/usr/bin/env python3
"""make.fun bounty news-image-20261126 — deterministic submission program.

Writes one image to /output/entry.png by copying the bundled front page
for Thursday 26 November 2026. No network, no randomness: two runs
produce identical bytes.
"""
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "frontpage.png"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
