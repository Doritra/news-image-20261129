[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Doritra/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Doritra/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# News Image — Sunday 29 November 2026

One image that sums up the world's news of Sunday 29 November 2026.

`entry.png` is a 1024x1024 front page with 40 stories reported that
day, grouped by region and field: Spain's snap election swinging
right as the People's Party and Vox win a majority, Pakistan sending
troops to Saudi Arabia after Houthi attacks, and a second night of
the drone war with Russia claiming 1,017 Ukrainian drones downed
lead the page, followed by sections for Europe and Ukraine,
Asia-Pacific, the Americas, the Middle East, Africa, technology and
cyber, science and health, and sport, plus a "day in numbers" strip.

## Run

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

`main.py` (Python 3, standard library only, no network) copies
`entry.png` to the output directory byte for byte, so repeated runs
write identical bytes.

## Rebuild the image

`build_image.py` renders `entry.png` programmatically with Pillow
from the story lists in that file. The render is deterministic:
fixed palette, fixed fonts, no clock and no randomness.

Stories were compiled on 30 November 2026 (Asia/Jakarta) from
reporting dated 29 November 2026 by AP, Reuters, AFP, Al Jazeera,
The Guardian and national outlets.
