# THE WORLD TODAY — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/zenganteng0987/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/zenganteng0987/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

One image that sums up the world's news of Saturday 5 December 2026, drawn as a
dense one-page newspaper: a masthead naming the day, a lead story (the mystery
plane that dropped leaflets over Havana), 11 more main stories with a drawn
scene each, a story locator map, a "THE DAY IN UTC" strip, a "DATE CHECK"
strip, and 27 one-line stories under "ALSO ON 5 DECEMBER" — 39 stories in all.

Every story was checked against reports dated 5 December 2026 (Reuters, AP,
AFP, BBC, WSJ, The Hindu, Al Jazeera, CNN, NBC). Friday-evening stories are
included because they were first reported in Asia on 5 December, as the
DATE CHECK strip on the image says.

## How it was built

`draw.py` (Python 3 + Pillow, DejaVu fonts) draws `entry.png` at 1024x1024
from scratch: no photos, no downloaded art, every scene is drawn with shapes
in code. `main.ts` (Node 22) only copies `entry.png` to the output directory
and checks the copy is a whole PNG under the 1 MiB limit.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Entry

- Competition: Sum up 5 December's world news in one image
  (news-image-20261205), $100, 50 places
- Owner: zenganteng0987
- Referral: 7z4nfrpv
