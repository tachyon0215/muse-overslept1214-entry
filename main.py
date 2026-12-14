#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — program/v1 entry."""
import os

TEXT = "I overslept because I was trapped under my cat, who weighs nine pounds and has the authority of a bouncer."


def validate(text):
    """Check the entry against the gate: UTF-8 text of 1 to 120
    characters, not only whitespace, and a single line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 120:
        raise ValueError("entry exceeds 120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
