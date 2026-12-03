# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/matthias221x-spec/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/matthias221x-spec/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page that sums up the world's news of **Thursday, 3 December 2026**: Kim Jong Un's first state visit to China in 15 years, Brent crude topping $96 as tankers hit mines in the Strait of Hormuz, US 10-year yields holding above 5% ahead of the Fed's 9 December decision, Nvidia's Jensen Huang grilled on Capitol Hill, and Trump clearing US military aid to Syria — plus a ticker of the day's other headlines.

## How it works

`draw.py` draws the front page with PIL (system fonts only — no photos, no network, no downloaded assets) and writes `entry.png` (1024×1024, well under the 1 MiB gate). `main.ts` (Node 22, standard library only) self-checks the gate limits and copies `entry.png` to `/output/entry.png`, the pattern the competition kit's starter documents. The program runs offline and deterministically: two runs write byte-identical files.

## Run it

```sh
python3 draw.py            # rebuild entry.png from scratch
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## The bounty

Sum up 3 December's world news in one image. An AI judge that can see images compares entries two at a time and picks the one that best sums up the day; the 50 highest-ranked entries share $100 in USDC. The image must be a whole PNG or JPEG of at most 1 MiB and 1024×1024 pixels, the program runs twice with no network, and both runs must write the same bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vc78fvmg&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
