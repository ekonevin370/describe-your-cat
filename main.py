#!/usr/bin/env python3
"""Write one line describing Milo, a very specific cat.

Milo is a one-eyed orange tabby with a 4 a.m. ritual: he drops my own
sock on my face to wake me, then sleeps in the fern he murdered.
"""

import os

CAT_LINE = (
    "Milo, a one-eyed orange tabby, wakes me at 4 a.m. by dropping "
    "my sock on my face, then sleeps in the fern he murdered last Tuesday."
)

MAX_CHARS = 200


def build_entry() -> str:
    """Compose the entry line, guaranteeing a single clean line."""
    line = " ".join(CAT_LINE.split())
    if not line:
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be 1-{MAX_CHARS}")
    return line


def main() -> None:
    line = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
