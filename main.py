#!/usr/bin/env python3
"""Entry program for the news-image-20261126 bounty.

Reads the front page bundled beside this file and writes it to the
output path the sandbox expects. A plain file copy: the same bytes
come out on every run, with no network access and no random data.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "frontpage.png")
TARGET = "/output/entry.png"


def run():
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(SOURCE, "rb") as handle:
        payload = handle.read()
    with open(TARGET, "wb") as handle:
        handle.write(payload)
    print("wrote", TARGET, len(payload), "bytes")


if __name__ == "__main__":
    run()
