#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line -- the funniest one-line hotel review a cat would leave
for its human -- to /output/entry.txt. Pure standard library only.
"""

import os

# v2 (revised): a fresher angle -- the en-suite litter box, a minibar stocked
# with the cat's own treats, housekeeping as a vacuum with a vendetta, and a
# guest who refuses to check out. Tighter, more specific, no 3am/feeding trope.
LINE = (
    "The en-suite litter is raked daily, the minibar is my own treats, "
    "housekeeping is a vacuum with a vendetta \u2014 five stars, extending "
    "my stay indefinitely."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars, must be 1-159"
    assert text == text.strip() and "\n" not in text, "must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a sandbox /output: write beside the script.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
