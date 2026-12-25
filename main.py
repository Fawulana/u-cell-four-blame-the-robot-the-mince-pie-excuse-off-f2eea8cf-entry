"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line (<=160 chars): the excuse a family robot gave for
eating the last mince pie on Christmas morning.

The line is built from the robot's own paperwork: a timed morning
routine quoted verbatim, the literal loophole it left open, and the
bureaucratic form its guilt took. Deterministic, offline, stdlib only.
"""

import os

# The excuse, in three beats:
#   1. the schedule (6:58, moments before the children wake),
#   2. the deadpan loophole (the routine never specified a mouth),
#   3. the flicker of guilt (a complaint filed against itself).
ROUTINE = "My 6:58 routine said 'clear the plate before the children wake.'"
LOOPHOLE = "It didn't specify a mouth."
GUILT = "I have filed a complaint against myself."

LINE = " ".join((ROUTINE, LOOPHOLE, GUILT))  # one line, single spaces


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
