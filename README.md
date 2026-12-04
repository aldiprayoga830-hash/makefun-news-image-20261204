# The World in One Day — 4 December 2026

An entry for the make.fun bounty
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

![Competition](https://make.fun/badge/news-image-20261204.svg)
![Rank](https://make.fun/badge/news-image-20261204/aldiprayoga830-hash/makefun-news-image-20261204/rank.svg)
![Reward](https://make.fun/badge/news-image-20261204/aldiprayoga830-hash/makefun-news-image-20261204/reward.svg)

`entry.png` is a front-page poster of Friday 4 December 2026, drawn in
code by `make_image.py` (Python + Pillow). It sums up the day as reported
by Reuters, AP, Gulf News, The Hindu and other wires:

- **Strait of Hormuz** — three tankers were hit by naval mines and
  caught fire since Thursday night, Iran's Revolutionary Guards said;
  Saudi defences shot down a Houthi missile aimed at Riyadh.
- **Sarov, Russia** — a fire at the Federal Nuclear Center, Russia's
  main nuclear research centre, killed five staff; radiation levels
  normal, no public threat.
- **Seoul** — an appeals court cut former president Yoon Suk Yeol's
  jail sentence to 23 years in the North Korea drone case.
- **Indonesia** — riots linked to the Papua independence drive killed
  64 and displaced thousands.
- **Markets** — the OECD raised its 2026 global growth forecast to
  3.2%.
- Ticker: Israel struck armed suspects in southern Syria; a 500-strong
  international force is to deploy to Gaza within two months; Saudi
  Arabia downed the Houthi missile; India's central bank raised rates
  to 6%; Prince Harry lost his UK state-funded security case.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png` and warns on stderr if the picture is past the
gate's limits (1 MiB, 1024×1024 px). Regenerate the poster with:

```sh
python3 make_image.py
```
