#!/usr/bin/env python3
"""joyboy1-recipe-3-ingredient: write one 3-ingredient recipe line to /output/entry.txt.

The line (136 chars): arborio rice + parmesan + butter, elevated by the
restaurant trick of finishing with cold butter off the heat (mantecatura),
which turns three pantry staples into a silky restaurant risotto.

Verified by a local run: the program writes exactly this line to the output
file (136 characters, 138 bytes UTF-8, one line, no trailing newline).
"""

import os

ENTRY = (
    "Simmer arborio rice in parmesan broth, finish with cold butter off the "
    "heat \u2014 silky restaurant risotto from just rice, parmesan, butter."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(ENTRY)}")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
