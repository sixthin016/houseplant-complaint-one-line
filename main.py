#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line -- make.fun entry.

A thirsty houseplant texts its owner after a week without water.
This program writes that one line to /output/entry.txt.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = "Your fern got misted. I got a motivational poster about resilience."

MAX_CHARS = 140
MAX_WORDS = 20


def output_dir():
    """Where entry.txt goes: the harness dir, else a local folder."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def validate(text):
    """The sealed gate: UTF-8, 1-140 chars, not only whitespace, <=20 words."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry is %d words, over the %d cap" % (len(words), MAX_WORDS))
    text.encode("utf-8")
    return text


def write_entry():
    text = validate(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


def main():
    path = write_entry()
    print("wrote %s (%d chars, %d words)" % (path, len(ENTRY), len(ENTRY.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
