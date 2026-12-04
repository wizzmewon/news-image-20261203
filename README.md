# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/wizzmewon/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/wizzmewon/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page that sums up the world's news of Thursday, 3 December 2026, in a single 1024x1024 image: a Russian strike on a Kyiv shopping centre, Warren Buffett's death at 96, Bitcoin's crash to a two-year low, Jensen Huang's Senate grilling, Kim Jong Un ending his state visit to China, and the US Senate passing the Epstein files bill — plus a ticker with Nepal, India and Gaza.

## Run it

```sh
python3 main.py
```

This copies `assets/entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` when set). No network, no randomness: two runs write byte-identical output.

## The image

`assets/entry.png` (1024x1024 PNG, ~120 KiB) was drawn with Pillow by `tools/render.py` — masthead, six numbered story panels with simple drawn icons, and a bottom ticker. Every headline was checked against reporting dated 3 December 2026:

- Kyiv mall strike — Reuters / AP, via Just Security Early Edition, 3 Dec 2026
- Buffett dies at 96 (died Tuesday 1 Dec) — CNN, Wall Street Journal, 1–3 Dec 2026
- Bitcoin falls ~12% to near $52,000 — AP, 3 Dec 2026
- Huang Senate hearing — AP / Wall Street Journal, 3 Dec 2026
- Kim's China visit ends — Reuters, 3 Dec 2026
- Epstein Files Transparency Act II passes Senate — reported 3 Dec 2026

---

<sub>Entered on [make.fun](https://make.fun/?ref=wizzmewon&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
