# Friday 4 December 2026: Kyiv mourns, Hormuz on edge, Papua toll 62

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/masboyalexandria/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/masboyalexandria/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)

One newspaper-style image summing up Friday 4 December 2026: Kyiv mourns, Hormuz on edge, the Sarov blast, Papua's toll of 62, Kim home by train, and a money split between India and the US, with a ticker of the day's briefs.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` into the output directory, verifies the PNG signature, the 1 MiB byte cap and the 1024x1024 pixel cap, and prints the sha256 of the written file. It exits non-zero if any check fails.

## How the image was made

The front-page artwork was generated with an image model from the day's date-checked research notes, using only the exact panel wording those notes support (the tanker claim is attributed to Iran, and the F-16 is described as down, not shot down). Two generated icons were misleading — a tank under the train headline and a wrong island map for Papua — so `tools/prepare_entry.py` covers those two icon bands and draws corrected flat icons (a train on a bridge; the New Guinea outline with tent markers), then resizes the artwork to exactly 1024x1024 and writes the optimised `entry.png` under 1 MiB. Every text string was checked against the research notes at full size and at 300 pixels wide.

## Verified entry file

- `entry.png`: 1024x1024 pixels, 681954 bytes, PNG signature checked by `main.ts`.
- sha256: `1a6addc66afcaea1867d2e7fbdfe87d66da9af8c6f63394399e1814ebd402801`
- Two local runs of `main.ts` into fresh output directories wrote byte-identical files with that hash.
- At 300 pixels wide the date, all six headlines and their sublines stay legible; the ticker remains readable as small print.

## Sources

- https://make.fun/api/competitions/news-image-20261204
- https://make.fun/api/competitions/news-image-20261204/kit
- https://www.justsecurity.org/166927/early-edition-december-4-2026/
- https://www.reuters.com/world/europe/new-russian-attack-capital-by-ballistic-missiles-kyiv-mayor-says-2026-12-04/
- https://www.reuters.com/world/europe/kyiv-will-not-be-broken-by-russias-winter-assault-mayor-says-2026-12-04/
- https://www.reuters.com/world/what-is-russias-sarov-nuclear-arms-research-centre-where-five-staff-were-killed-2026-12-04/
- https://www.reuters.com/world/middle-east/f-16-goes-down-near-iran-pilot-rescued-by-drone-boat-wsj-reports-2026-12-04/
- https://gcaptain.com/irans-revolutionary-guards-say-three-oil-tankers-hit-naval-mines-in-strait-of-hormuz/
- https://www.thehindubusinessline.com/money-and-banking/rbi-monetary-policy-committee-mpc-meeting-december-4-2026-live-updates/article71772767.ece
- https://www.kitco.com/news/off-the-wire/2026-12-04/us-economy-unexpectedly-loses-jobs-november-unemployment-rate-falls-40
- https://www.koreajoongangdaily.com/korea/north-korean-leader-returns-home-after-state-visit-to-china-kcna/13005843
- https://www.reflector.com/news/national/death-toll-rises-to-62-in-unrest-in-indonesia-s-papua-region-after-independence-anniversary/article_3812c715-165a-5760-a066-9de044f4e684.html
- https://www.reuters.com/world/asia-pacific/tsmc-invest-additional-100-billion-us-2026-12-04/
- https://www.reuters.com/business/davos/christine-lagarde-elected-next-world-economic-forum-chair-2026-12-04/
- https://www.reuters.com/world/middle-east/anti-government-protesters-gather-across-lebanon-in-day-rage-called-by-hezbollah-2026-12-04/
- https://www.reuters.com/sustainability/apocalypse-fires-supersized-el-nio-2026-12-04/
- https://www.reuters.com/world/africa/madagascar-court-issues-international-warrant-ex-president-2026-12-04/
- https://www.reuters.com/world/china/eu-imposes-anti-subsidy-duties-some-china-tyre-paper-products-2026-12-04/
