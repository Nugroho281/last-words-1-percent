#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes one line to /output/entry.txt: the last words of a phone at 1%
battery. The phone spends its final percent deleting the owner's search
history -- its secrets die with it. Pure Python stdlib only.
"""

import os

LINE = "1% left, deleting your search history first. Your secrets die with me."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_entry(line: str) -> None:
    """Gate mirror: exactly one line, 1-200 chars, not only whitespace,
    ending in sensible terminal punctuation."""
    if not line or line.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")


def main() -> None:
    validate_entry(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    # No trailing newline: the file is exactly the line, so the byte
    # count shown by the leaderboard is the line's own 70 bytes.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must be byte-identical to the line,
    # so a stray newline or encoding slip cannot silently change the entry.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written entry does not match the validated line")
    print("wrote %d bytes to %s" % (len(written), path))


if __name__ == "__main__":
    main()
