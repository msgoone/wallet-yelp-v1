"""Wallet's one-line Yelp review of its owner's spending."""

import os

LINE = (
    "★★☆☆☆ He pays $14.99 a month for an app that warns him he's "
    "overspending, then overrides it at 2:14 a.m. for $86 of 'emergency' "
    "snacks. I warned him for free."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
