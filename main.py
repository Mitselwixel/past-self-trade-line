#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single sharp line of advice to your past self before a bad trade
to /output/entry.txt.
"""

import os

LINE = (
    "Past me, don't open that 25x ETH long at $3,412 \u2014 it liquidates "
    "at $3,280 in 40 minutes, and you'll spend the next month explaining "
    "leverage to your girlfriend while she explains the breakup to you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
