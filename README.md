# The World Today — Friday, 27 November 2026 (REVISED 2)

[![News Image 27 November 2026](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/itserwe/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/itserwe/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image that sums up Friday 27 November 2026's world news: 38 stories from
five regions, led by Iran denying any role in the Kuwait drone deaths, Trump's
call on Putin to end all aggression in Europe, and New Zealand's coalition
finishing one seat short of a majority.

Second revision vs the first: the evening news of 27 November is in (Iran's
denial and joint-probe offer, Russia's 155-drone barrage with NATO jets
scrambled, the EU budget deadlock, the Mecca defence pact), every lead now
carries its own procedural scene, and every secondary story carries a drawn
64px scene with a region colour bar. The front page is drawn with PIL in the
revision session (`entry.png`, 1024×1024): masthead, the day in UTC, a world
map with numbered, region-coloured pins (leader lines where they crowd),
three leads, eleven second stories, and twenty-four one-line briefs. Every
story was first reported on 27 November 2026, with a DATE CHECK note for
what was left out on purpose.

Referral: https://make.fun/r/41zx1mma

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` uses the standard library only: it copies `entry.png` next to it
into `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Pillow is imported
only behind a guard and is never needed at run time.
