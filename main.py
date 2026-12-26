#!/usr/bin/env python3
"""Funniest one-line review of your own life in 2026.

Written like a film critic who sat through the whole
year: the hero's great quest is opening tabs, the plot
never resolves, and the star rating is honest.
One sentence, deterministic.
"""

import os

LIMIT = 200
LINE = ("A slow-burn drama where the hero bravely opens 47 tabs, "
        "answers none of them, and calls it research: three "
        "stars, would nap through it again.")


def line():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(line() + "\n")
    print(line())


if __name__ == "__main__":
    main()

# Second revision Dec 26: kept 47 tabs; any rounder
# number sounded invented, and the nap stays.
# Third pass Dec 26: ran it, output unchanged.
