#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

Writes one dog-written Yelp review of the mailman to /output/entry.txt:
a single line, 1-200 characters, deterministic (byte-identical every run).
Python 3.13, standard library only, no network, no input files.
"""

import os

REVIEW = (
    "The mailman smells like ten adventures, rings my doorbell, and leaves "
    "without a single belly rub \u2014 yet here I am, guarding his route "
    "like it\u2019s my job. \u2605\u2605\u2605\u2605\u2605"
)


def main():
    # Exactly one line, no trailing newline: the gate counts characters,
    # and a stray newline would read as a second (empty) line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
