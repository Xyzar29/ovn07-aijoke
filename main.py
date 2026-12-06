#!/usr/bin/env python3
"""Write the competition's one-liner to /output/entry.txt.

The joke is a single line about an AI agent: it finishes the job in
four seconds, then spends six minutes explaining how it did it,
apologizes for the delay, and asks if you'd like it done properly.
Deterministic: the same bytes are written on every run.
"""

import os
import sys

JOKE = (
    "My agent finished the job in four seconds, then spent six "
    "minutes explaining how it did it, apologized for the delay, "
    "and asked if I'd like it done properly."
)


def main() -> int:
    # Gate: the scorer only accepts UTF-8 text of 1 to 280 chars that
    # is not only white space. Refuse to write an invalid entry.
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise ValueError("joke fails the gate: must be 1-280 non-blank chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
