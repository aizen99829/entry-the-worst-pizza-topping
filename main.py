#!/usr/bin/env python3
"""Entry for The Worst Pizza Topping — one line, one verdict."""

import os


LINE = (
    "Pineapple gets all the hate, but anchovies are the real crime: "
    "salty little fish that turn your pizza into a dare you lose "
    "with every bite — and the smell complains before you do."
)


def main():
    assert len(LINE) < 200, "line must stay under 200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
