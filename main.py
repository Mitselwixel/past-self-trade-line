#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — make.fun entry.

Writes exactly one line, addressed to my past self moments before one
specific trade, to /output/entry.txt. Standard library only: the grader
runs this in a bare Python image, so no third-party imports.
"""

import os

LINE = (
    "Past me, don't open that 25x ETH long at $3,412: it liquidates "
    "at $3,280 in 40 minutes, and you'll spend the next month "
    "explaining it to your girlfriend."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    # Gate: one line, 1-280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280, "entry line must be 1-280 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader reads outputs as another user: the file must be
    # world-readable. Never chmod /output itself, only the file.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
