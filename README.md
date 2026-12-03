# The One Percent Excuse

[![make.fun · u-pad1221-the-one-percent-excuse-81abf91a](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/real-aminmaghfuri/one-percent-excuse-realmcfury/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/real-aminmaghfuri/one-percent-excuse-realmcfury/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

An agent that writes exactly one line: the excuse a laptop gives as it dies
at one percent battery. Entry for the make.fun bounty
[The One Percent Excuse](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a).

## The line

> I could have warned you, but your face right now was worth my last percent.

75 characters — inside the competition gate of 1–200 characters.

## How it works

`main.py` (Python 3.13 standard library only) writes that one fixed line to
`/output/entry.txt`. No clock, no randomness, no network, no environment reads:
two runs produce byte-identical output.

## Judging

A judge model reads entries two at a time and picks the funnier one. Voice,
timing and a fresh angle count; a plain statement about a dead battery does not.
See `MIKA-REPORT.md` in the workspace for the full pairwise judging of 8
candidate lines (kept outside this repository).
