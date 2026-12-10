#!/usr/bin/env python3
"""Write an original, inspired-by home perfume recipe to /output/entry.txt.

The blend is built only from the published note family: saffron and
jasmine over amberwood/ambergris, on fir balsam, cedar, sugar-cane
sweetness, ambroxan and oakmoss.  It is not a commercial formula.
"""

import os

ENTRY = """CRIMSON AMBER — inspired-by 10 ml (not a copy)
Pre-dilutions from Perfumer's Apprentice/Pell Wall; 1 drop ≈ 0.05 ml. In a vial, in order, add concentrate 1.80 ml/36 drops: Ambrox Super 10% in DPG 0.60 ml/12 (ambergris-amberwood); ethyl maltol 10% 0.30/6 (sugar cane); Atlas cedarwood 0.20/4; Iso E Super 0.10/2 (dry amberwood); fir balsam 50% 0.10/2; Evernyl 10% 0.05/1 (oakmoss effect); Hedione 0.25/5 (airy jasmine); jasmine 10% 0.10/2; Safraleine 10% 0.10/2 (saffron). Base first, top last.
Swirl, add 8.20 ml perfumer's alcohol (96% ethanol, not rubbing alcohol): 10.00 ml, 18% concentrate. Cap, shake.
Macerate 14 days cool/dark, shake daily week 1; blotter-test days 7 and 14. Ready when saffron's medicinal edge folds into warm amber/sweet fir; if sharp, rest 7 more days.
Too sweet? Next batch swap 1 ethyl-maltol drop for 1 Hedione. Wear 2 sprays on pulse points; don't rub. Patch-test; avoid eyes, broken skin, flame, children. Store upright, cool/dark; use within a year.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
