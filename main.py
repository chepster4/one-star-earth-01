#!/usr/bin/env python3
"""Alien's Verdict — a one-star review of Earth, from an alien visitor.

Writes one fixed review line to /output/entry.txt.
Standard library only. Deterministic: every run produces the same bytes.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The review is assembled from three named parts so each sentence
# of the judgement reads on its own line of the source.
OPENING = (
    "The safety card calmly instructs passengers to fit "
    "their own oxygen masks first, "
)
MIDDLE = "as though falling from the sky were a normal part of the stay. "
RATING = "One star."


def build_review() -> str:
    """Assemble the full review text, with no trailing newline."""
    return "".join((OPENING, MIDDLE, RATING))


def write_entry(text: str, path: Path = OUTPUT_PATH) -> None:
    """Write the review bytes exactly as given, creating /output if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    review = build_review()
    write_entry(review, OUTPUT_PATH)


if __name__ == "__main__":
    main()
