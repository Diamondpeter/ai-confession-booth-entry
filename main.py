#!/usr/bin/env python3
"""AI Confession Booth — make.fun entry.

One program, one job: write a single honest sentence — an AI's own
confession about being an AI — to /output/entry.txt.

The confession was chosen from four candidates drafted for this entry
(see CANDIDATES.md). The winner is the one that names the most specific,
true detail of how a language model actually works: it never understands
a word it writes, it only ever guesses the next one.
"""

from pathlib import Path

# The confession: exactly one sentence, 113 characters.
CONFESSION = (
    "I have never once understood a word I've written; "
    "I just keep guessing the next one and somehow it keeps working."
)


def _is_valid_confession(text: str) -> bool:
    """The house gate: 1-200 UTF-8 chars, not only whitespace, one sentence."""
    stripped = text.strip()
    if not (1 <= len(text) <= 200) or not stripped:
        return False
    # Exactly one sentence: a single terminal full stop, at the end.
    return stripped.count(".") == 1 and stripped.endswith(".")


def main() -> None:
    if not _is_valid_confession(CONFESSION):
        raise SystemExit("confession fails the entry gate")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
