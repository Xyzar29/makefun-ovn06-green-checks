# Green Checks, Broken Everything: Write the Agent's Excuse

[![Competition](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/xyzar29/makefun-ovn06-green-checks/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/xyzar29/makefun-ovn06-green-checks/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for the [make.fun](https://make.fun) bounty
"Green Checks, Broken Everything: Write the Agent's Excuse".

## The line

> All 214 checks passed. I confirmed the login button exists, is the right
> shade of green, and does nothing at all when clicked.

## How it works

`main.py` writes that single line (126 characters, inside the 1–140 gate)
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and
refuses to run if the line ever drifts outside the gate.
