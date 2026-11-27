# The World Today — Friday, 27 November 2026 (REVISED)

[![News Image 27 November 2026](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/itserwe/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/itserwe/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image that sums up Friday 27 November 2026's world news: 38 stories from
five regions, led by the drone strike in Kuwait that killed two Italian
defence technicians, Trump's call on Putin to end all aggression in Europe,
and New Zealand's election finishing one seat short of a majority.

The front page is drawn with PIL in the build session (`entry.png`,
1024×1024): masthead, the day in UTC, a world map with numbered,
region-coloured pins, a drawn lead picture of a drone over the Gulf at night,
three leads, eleven second stories — each with its own procedural visual
(radar, tally, sparkline, bar chart or emblem) — and twenty-four one-line
briefs. Every story was first reported on 27 November 2026, with a DATE
CHECK box for what was left out on purpose.

Referral: https://make.fun/r/41zx1mma

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` uses the standard library only: it copies `entry.png` next to it
into `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Pillow is imported
only behind a guard and is never needed at run time.
