#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review (R2) — one dog-written Yelp review.

Writes exactly one line to /output/entry.txt: a dog reviews the park
through its squirrels, and the star rating is the joke.
Standard library only; deterministic (byte-identical on every run).
The line is a fixed string: no randomness, no time, no I/O besides the
single output write, so the grader's two runs agree byte for byte.
"""

from pathlib import Path

LINE = (
    "The park\u2019s squirrels climb just out of reach, chatter down at me, "
    "then vanish \u2014 five stars, catching one would ruin the whole game. "
    "\u2605\u2605\u2605\u2605\u2605"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
