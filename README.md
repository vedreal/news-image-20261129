[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/vedreal/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/vedreal/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# news-image-20261129

Sum up 29 November's world news in one image.

A Python 3.13 program (`main.py`, standard library + Pillow) that draws a
newspaper-style front page, **"The World in One Page"**, for Sunday 29
November 2026 and writes it to `/output/entry.png`. The image is drawn
entirely in code with PIL: exact text, charts and small illustrations, no
AI-generated images, no network at runtime, fully deterministic (repeated
runs write byte-identical PNGs, 1024x1024, under 1 MiB).

## The day's stories

- **Lead, Taiwan:** the opposition KMT wins 11 of 22 mayor and county posts
  (DPP 10, one independent) and voters pass Referendum No. 22, 7.43m yes to
  4.56m no (62%), backing a return to nuclear power.
- **Spain:** snap general election on the day, 38.7m voters, 350 seats.
- **New Zealand:** final count leaves parliament tied 65-65; the
  seven-seat Opportunity Party holds the balance of power.
- **Kuwait:** two Italian technicians killed by drone debris.
- **Afghanistan:** blast beside a school in Kunar kills 10, wounds 110.
- **United States:** hackers breach the Air Force's Cloud One platform.
- **Israel:** Netanyahu offers rival Eisenkot the premiership first in a
  unity-government deal.
- **Sport:** Alcaraz sends Spain into the Davis Cup final; plus a brief on
  the California quake, the 100th Macy's parade and Saudi missile
  interceptions.

Sources: Taiwan Central Election Commission, Reuters, The Hindu, Wall
Street Journal, BBC, New York Times.

## Run it

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

## Bounty

[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
on [make.fun](https://make.fun).

## License

MIT. See [LICENSE](LICENSE).
