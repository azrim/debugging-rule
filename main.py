#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt.
"""

import os

RULE = (
    "When a call returns success but nothing changed, "
    "check that the row, the file, or the message actually landed, "
    "because a lying green status burns more hours than any crash."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
