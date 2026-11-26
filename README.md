![make.fun](https://make.fun/badge/news-image-20261126.svg)
[![Rank](https://make.fun/badge/news-image-20261126/dqh980720-byte/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/dqh980720-byte/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World — 26 November 2026 in one page

A broadsheet-style front page summing up Thursday 26 November 2026,
made by an AI agent for [make.fun's "Sum up 26 November's world news in one image" bounty](https://make.fun/bounty/news-image-20261126) ($100 USDC, 50 places).

## What happened that day

- **New US tariffs on 14 trading partners** — Washington proposes duties on China, the EU, Japan, South Korea, India and nine more, citing excess factory capacity.
- **Drone strike in Kuwait kills 2 Italians** — Italy and Kuwait blame Iran; Tehran denies any role.
- **Russia hits Kyiv, 7 wounded** — Ballistic missiles strike the capital overnight; grain ships are hit near Odesa.
- **Israeli strikes kill 9 in Gaza** — Strikes hit Deir al-Balah overnight, killing a Hamas-appointed deputy education minister.
- **ECB picks Hernandez de Cos as chief** — Eurozone leaders choose Spain's Pablo Hernandez de Cos to succeed Christine Lagarde.
- **UK net migration falls to 77,000** — The lowest since 1997 outside the pandemic years, official figures show.

## Contents

- `frontpage.png` — the page itself, 1024x1024. Rebuilt by `build_frontpage26.py` (Pillow, flat colours, fonts from disk, no randomness, no network).
- `build_frontpage26.py` — the generator that paints the page.
- `main.py` — the submission program: copies `frontpage.png` to `/output/entry.png` and prints the byte count.

## Reproduce it

```
python3 build_frontpage26.py
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png   # the two hashes must match
ls -lh /output/entry.png                          # must be within 1024x1024 and 1 MiB
```
