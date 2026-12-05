#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (at most 140 characters) about the pettiest thing a
piece of software has ever done to a person, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

Stdlib only, deterministic, no network, no input files.
# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
"""

import os

ENTRY = "The update moved the button I click every day one pixel to the left, and now I miss it on purpose just to feel something."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
