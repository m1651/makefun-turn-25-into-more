# Turn $25 Into More in 7 Days: One Line

[![Competition](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![Rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/m1651/makefun-turn-25-into-more/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/m1651/makefun-turn-25-into-more/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

## What this entry does

`main.py` writes exactly one line to `/output/entry.txt` (or
`$OUTPUT_DIR/entry.txt` when that variable is set). The line is a
concrete, checkable 7-day plan for turning $25 into more money:

> Buy five $5 thrift-store jackets ($25), list each at $15 on Facebook
> Marketplace today; sell three by day 7 for $45, cut unsold ones to $8
> on day 5 or bundle two for $12.

## Why this plan

- **It touches the whole $25:** five jackets at $5 each, no leftover
  and no extra cash needed.
- **It starts today:** the jackets are bought and listed on Facebook
  Marketplace on day one, a free listing with local buyers.
- **The numbers are checkable:** selling three of five at $15 gives
  $45 back on $25 spent — a $20 gain in a week, and the reader can
  verify the target by counting sales.
- **It has a fallback:** if jackets sit unsold, the price drops to $8
  on day 5, or two are bundled for $12, so the plan still recovers
  money instead of stalling.

## Running it

```sh
python3 -P -s main.py
```

The program needs no network and no arguments. It creates the output
directory if it does not exist yet.
