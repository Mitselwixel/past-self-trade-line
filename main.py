#!/usr/bin/env python3
"""One line to your past self before that trade.

Writes exactly one line of advice to /output/entry.txt.
"""

LINE = (
    "Past me, that 25x ETH long at $3,412 liquidates at $3,280 in 40 minutes — "
    "you'll lose $4,700 of rent money and spend the next month telling your "
    "girlfriend it was 'just a dip'."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
