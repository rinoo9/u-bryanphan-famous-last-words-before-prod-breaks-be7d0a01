#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before
it breaks production, to /output/entry.txt.
"""

import os

LINE = "Relax, I backed up the database to /tmp right before dropping the table."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
