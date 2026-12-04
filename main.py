#!/usr/bin/env python3
"""One-Star Review, Written by the Cat -- Akun 1, v2.

A house cat's one-star review of its owner's work-from-home setup.
Three short beats: the rating up front, a priced grievance about the
stolen sunbeam, then the punch -- the complaint itself gets sat on.
Gate: 1-130 characters, roughly 20 words.
"""
import os

CHAIR_PRICE = 240


def build_line():
    parts = [
        "One star.",
        "He bought a $%d chair and still sits on my sunbeam." % CHAIR_PRICE,
        "I filed a complaint.",
        "He sat on it.",
    ]
    return " ".join(parts)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_line())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
