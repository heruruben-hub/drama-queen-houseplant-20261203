# SPDX-License-Identifier: MIT
"""Drama Queen Houseplant: one neglected houseplant's final line."""

import os

LINE = (
    "Day 23 without water: I leave my pot to the cat, my corpse to "
    "science, and you, darling, exactly what you gave me — nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
