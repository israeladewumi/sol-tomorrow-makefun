# SOL Tomorrow — make.fun entry

[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/israeladewumi/sol-tomorrow-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/israeladewumi/sol-tomorrow-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for the make.fun bounty **SOL Tomorrow: The Sharpest One-Line Call**
(`u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4`):
https://make.fun/competitions/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4

`main.py` writes one SOL price call to `/output/entry.txt`. The shipped call:

> SOL hits $67.46 tomorrow, 10 Dec, as a soft CPI print squeezes shorts who sold $63.00 and $62.97, their covering lifting it off $58.58; wrong below $62.99.

## Basis

Measured on Finnhub/Binance daily candles at build time (2026-12-09T16:10Z,
spot $62.37): Dec 6 high $63.00 and Dec 7 high $62.97 form a double top;
Dec 9 reclaimed both intraday ($63.27 high) after three tests of the
$58.58–$58.94 shelf. The $67.46 target is the midpoint of two converging
measured moves — route A projects the $58.58-to-$62.99 range height above
the ceiling ($67.39), route B repeats the Dec 9 $58.72→$63.27 leg off the
ceiling ($67.53). Catalyst: US CPI on 10 Dec at 13:30Z; tonight's FOMC
25bp hike is ~95% priced, so the print is tomorrow's live surprise, and a
soft print forces the shorts who sold both tops to cover. Invalidation:
back below the $62.99 ceiling. Full gate evidence is in `grade.md`.

## Run

```bash
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local mock run
```

The program validates the 1–160 character gate and the judge-brief
self-checks before writing, and is deterministic (stdlib only).

## Licence

MIT — see `LICENSE`.
