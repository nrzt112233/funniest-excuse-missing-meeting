#!/usr/bin/env python3
"""Write the funniest excuse for missing a meeting to /output/entry.txt.

One short line: a single English sentence, at most 20 words, that an
employee could actually say to their boss after completely forgetting
an important meeting. Standard library only, no network, deterministic.
"""

import os
import sys

EXCUSE = (
    "Turns out I was in the meeting, just the wrong one, "
    "for forty minutes, nodding along to a stranger's budget."
)

MAX_WORDS = 20
MAX_CHARS = 150


def validate_excuse(line: str) -> None:
    """Check the excuse meets the competition rules before writing it."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("excuse is empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("excuse must be a single line")
    if not stripped.endswith("."):
        raise ValueError("excuse must be a single sentence ending with '.'")
    if stripped.count(".") != 1:
        raise ValueError("excuse must be exactly one sentence")
    words = stripped.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"excuse has {len(words)} words, over the {MAX_WORDS}-word limit"
        )
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(
            f"excuse is {len(stripped)} chars, outside the 1-{MAX_CHARS} range"
        )


def resolve_output_path() -> str:
    """Pick /output/entry.txt, falling back to a local output/ dir."""
    preferred = os.path.join("/output", "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        return preferred
    except OSError:
        # Fallback for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    try:
        validate_excuse(EXCUSE)
    except ValueError as exc:
        print(f"error: invalid excuse: {exc}", file=sys.stderr)
        raise SystemExit(1)
    target = resolve_output_path()
    # Normalize: strip stray whitespace, then exactly one trailing newline.
    content = EXCUSE.strip() + "\n"
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


if __name__ == "__main__":
    main()
