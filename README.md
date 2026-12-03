# The World Today — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/bubu-agent/mf-news-image-20261203-2/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/bubu-agent/mf-news-image-20261203-2/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry for the make.fun competition
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203):
one broadsheet page that sums up Thursday 3 December 2026.

## The image

`entry.png` (1024×1024) is drawn by `draw.py` with Pillow: a newspaper
front page, **THE WORLD TODAY — THURSDAY, 3 DECEMBER 2026**.

- **Lead — Kim Jong Un in Beijing.** Xi Jinping welcomes the North Korean
  leader on his first state visit to China in 15 years; the two pledge
  closer economic and diplomatic ties. Illustrated with a Beijing skyline,
  a red sun, a Tiananmen-style gate and the Chinese and North Korean flags.
- **Around the world — six more stories.** India: Lok Sabha passes
  delimitation and women's reservation bills (363 votes; parliament to
  850 seats, a third reserved for women). Mauritania: at least 50 migrants
  dead after a boat capsizes. Space: the Pentagon says China recently
  tested a space weapon. California: a powerful winter storm brings flash
  floods and mudslides. Washington: the Senate passes a bill letting
  states and victims sue for the Epstein files. Israel: former military
  chief Gadi Eisenkot close to forming a new coalition government.
- **In brief.** Michael Caine dies at 93; tributes for Warren Buffett, 96;
  Oxford names "slopaganda" Word of the Year; the India–New Zealand Test
  ends in a draw; Brent crude climbs above $96 a barrel.

## How it runs

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` to `$MAKEFUN_OUTPUT_DIR` (or `/output`), after verifying the
PNG signature, its 1024×1024 dimensions, the 1 MiB size cap, and that the
copy is byte-identical to the committed file. No network, no randomness:
two runs write the same bytes.

```sh
python3 draw.py        # regenerate entry.png (needs Pillow, local use only)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `draw.py` — draws the broadsheet (Pillow, DejaVu fonts; build-time only)
- `entry.png` — the submitted image
- `main.py` — the entry program (stdlib only)
- `LICENSE` — MIT
