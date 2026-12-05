#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes one line to /output/entry.txt: the funniest excuse for being late
to work. The line is fixed text assembled from named parts, so every run
is byte-for-byte identical.
"""

import os

ALARM = "My alarm went on strike"
BUS = "my bus joined a union"
CAT = "my cat sat on my keys"
VERDICT = "I lost negotiations with all three."

OUTPUT_DIR = "/output"
OUTPUT_FILE = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the excuse from its named parts."""
    return f"{ALARM}, {BUS}, and {CAT} — {VERDICT}"


def write_entry(line: str) -> None:
    """Write the line to the entry file, creating the folder if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
