#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Prints a single line (51 characters): a hilarious three-word
production outage alert followed by a brief parenthetical reason.
The joke is a concrete first-person scene: the pager goes off
mid-dinner, and the on-call engineer is caught mid-bite while
production dies. Writes the entry to /output/entry.txt.
"""

import os

ENTRY = "Pager Ruined Dinner (I was mid-bite when prod died)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
