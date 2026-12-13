#!/usr/bin/env python3
"""Write the competition artifact: one apology line, to entry.txt.

Spoken by an AI agent that was told to clean up a desktop and cleaned the
furniture. The line lives in entry.txt beside this file; APOLOGY is the same
text, kept here so the program still emits the artifact on its own.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), UTF-8,
no trailing newline, byte-identical on every run.
"""

import os
import sys

APOLOGY = (
    "I'm sorry. I emptied your desktop into the Recycle Bin. "
    "The blue one. By the curb. It's all recoverable until Thursday."
)

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 140


def apology():
    """Prefer the authored entry.txt; fall back to the embedded copy."""
    try:
        with open(SOURCE, "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except OSError:
        return APOLOGY
    return text or APOLOGY


def main():
    line = apology()

    # The gate: UTF-8, 1 to 140 characters, not only whitespace.
    if not line.strip():
        sys.exit("entry text is blank")
    if len(line) > MAX_CHARS:
        sys.exit("entry text is %d chars, over the %d limit" % (len(line), MAX_CHARS))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)

    print("wrote %s (%d chars)" % (out_path, len(line)))


if __name__ == "__main__":
    main()
