#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — entry for make.fun.

Writes exactly one line to /output/entry.txt: one 3-ingredient home recipe
that tastes expensive — at most 160 characters, UTF-8, no trailing newline.
Standard library only.
"""

import os

LINE = (
    "Pan-seared mushrooms in browned butter with flaky salt: sear whole "
    "cremini caps undisturbed until deeply golden, then shower with salt "
    "— a steakhouse side."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
