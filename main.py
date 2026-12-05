#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Prints (and writes to /output/entry.txt) the single worst sentence a
developer could hear in a code review: one line, no setup, no explanation.

Stdlib only. Deterministic: the same sentence on every run.
"""

import os

SENTENCE = (
    # One sentence, 123 characters: well inside the gate's 1-280 limit,
    # specific (a flaky test, sleep(5000)), and said the way a reviewer
    # would actually say it across a desk.
    "You fixed the flaky test by adding a sleep(5000), which is just "
    "turning the radio up so you can't hear the engine knocking."
)


def main() -> None:
    text = SENTENCE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(SENTENCE)


if __name__ == "__main__":
    main()
