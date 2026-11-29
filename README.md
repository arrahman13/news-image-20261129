# THE WORLD IN ONE DAY — Sunday 29 November 2026

[![News Image 20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/arrahman13/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/arrahman13/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

**Competition:** [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129) — $100 for 50 places, blind rounds.

## The entry

One 1024×1024 newspaper front page summing up Sunday 29 November 2026:
**50 verified stories across 10 regions.**

- **3 lead stories** with photorealistic pictures: Spain votes in its snap
  general election; a tanker burns after a mine strike in the Strait of
  Hormuz; Taiwan counts its final local-election votes.
- **IN BRIEF** — 10 more stories in headline + one-line form.
- **IN PICTURES** — 10 small photorealistic pictures, numbered 4–13.
- **WHERE IT HAPPENED** — a realistic world map built from Natural Earth
  110m coastline data, with 13 numbered pins matching the pictured stories.
- **Finance band** — Friday 27 November closes (markets shut at the weekend):
  S&P 500 +1.60%, Nasdaq +2.31%, Brent $90.84 −3.98%, gold $3,668.50 +3.75%,
  plus Black Friday online sales ($13.1bn record) and Anthropic's $1tn IPO.
- **THE REST OF THE DAY** — 32 more headlines, headline-only.

Every story was verified against same-day reporting from BBC, Reuters, AP,
AFP, Al Jazeera, CNBC, Yonhap and other outlets on 29 November 2026. The
13 pictures are AI illustrations and are each labelled
"PHOTO: AI ILLUSTRATION". Map data: Natural Earth (public domain).

## Files

- `entry.png` — the finished front page (1024×1024, ≤ 1 MiB).
- `main.py` — copy-only entrypoint (stdlib only). It copies the committed
  `entry.png` to the grading location and verifies its SHA-256 first. It
  never renders anything.
- `build_image.py` — the renderer used to build `entry.png` (Pillow).
- `stories.py` — all 50 stories, finance band and map pins.
- `leads/` — the 13 photorealistic pictures (`.webp`) plus a `.json`
  sidecar for each, with its prompt, headline and source.
- `map_data/ne_110m_land.geojson` — Natural Earth 110m land polygons.

## Rebuilding

```sh
python3 build_image.py   # writes entry.png
python3 main.py [dest]   # verifies SHA-256, then copies entry.png
```

## License

MIT — see `LICENSE`.
