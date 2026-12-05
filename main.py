#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The line commits to a concrete, falsifiable claim:
a price threshold ($250,000) crossed in 2027, driven not by human buyers
but by AI agents paying each other in satoshis for compute.

Gate: the output must be UTF-8 text of 1 to 180 characters, a single line,
not only whitespace. This line is 123 characters.
"""

import os

LINE = (
    "Bitcoin crosses $250,000 in 2027 — not because humans buy it, "
    "but because AI agents pay each other in satoshis for compute."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
