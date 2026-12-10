# Crimson Amber — Baccarat Rouge 540 home recipe (inspired-by)

[![make.fun bounty](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/auliazqva/baccarat-rouge-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/auliazqva/baccarat-rouge-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

An original, inspired-by 10 ml home blend built from the public note
family — saffron and jasmine over amberwood/ambergris, on fir balsam,
cedar, sugar-cane sweetness, ambroxan and oakmoss. It is not a copy of
any commercial formula. `main.py` writes the recipe (≤1000 characters)
to `/output/entry.txt`.

## Formula check

1 drop ≈ 0.05 ml. Concentrate = 1.80 ml / 36 drops, then 8.20 ml
perfumer's alcohol → 10.00 ml at 18% concentrate by volume.

| Material (stock) | ml | drops | % of concentrate* |
|---|---:|---:|---:|
| Ambrox Super 10% in DPG | 0.60 | 12 | 33.3 |
| Ethyl maltol 10% | 0.30 | 6 | 16.7 |
| Atlas cedarwood | 0.20 | 4 | 11.1 |
| Iso E Super | 0.10 | 2 | 5.6 |
| Fir balsam 50% | 0.10 | 2 | 5.6 |
| Evernyl 10% (oakmoss effect) | 0.05 | 1 | 2.8 |
| Hedione | 0.25 | 5 | 13.9 |
| Jasmine absolute 10% | 0.10 | 2 | 5.6 |
| Safraleine 10% (saffron) | 0.10 | 2 | 5.6 |
| **Total concentrate** | **1.80** | **36** | **100.2** |

\* Percentages are rounded to one decimal, so they total 100.2; the
exact shares are drops/36. Pre-diluted stocks keep the potent saffron,
jasmine, sweetener and moss materials measurable with a dropper and
below harsh levels in the finished spray. Evernyl gives the oakmoss
effect without raw oakmoss extract.

## Run

```sh
python3 main.py && cat /output/entry.txt
```

Patch-test any home blend, keep it away from flame, eyes and broken
skin, and follow each supplier's safety data for its materials.
