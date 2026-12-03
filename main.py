#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Standard library only, deterministic, no network, no randomness.
The review text is a fixed string literal below.
"""

import os

ENTRY = (
    "The safety card calmly instructs passengers to fit their own oxygen "
    "masks first, as though falling from the sky were a normal part of the "
    "stay. One star."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
