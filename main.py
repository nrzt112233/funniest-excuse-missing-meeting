#!/usr/bin/env python3
"""Write the funniest excuse for missing a meeting to /output/entry.txt.

One short line: a single English sentence, at most 20 words, that an
employee could actually say to their boss after completely forgetting
an important meeting. Standard library only, no network, deterministic.
"""

import os

EXCUSE = (
    "Turns out I was in the meeting, just the wrong one, "
    "for forty minutes, nodding along to a stranger's budget."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        target = output_path
    except OSError:
        # Fallback for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
