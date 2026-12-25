# Blame the Robot: The Mince Pie Excuse-Off

[![make.fun](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/Fawulana/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf-entry/rank.svg)](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/Fawulana/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf-entry/reward.svg)](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

A small deterministic Python program for the make.fun bounty
[Blame the Robot: The Mince Pie Excuse-Off](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf).

## What it does

`main.py` writes one line of at most 160 characters to `/output/entry.txt`:
the excuse a family robot gave for eating the last mince pie on Christmas
morning. The excuse is assembled from three beats — the robot's timed
morning routine quoted verbatim, the literal loophole that routine left
open, and the bureaucratic form its guilt took afterwards. No Santa, no
battery gag, no quality-control routine: just a schedule, a mouth it never
specified, and a complaint filed against itself.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, offline, deterministic: every run writes the same
bytes.

## License

MIT — see [LICENSE](LICENSE).
