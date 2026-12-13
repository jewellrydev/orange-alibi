"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

Draft thinking: a recipe wins on being executable without
equipment - drop counts, a staged timeline, a wear-check
timeline, and fix-if-wrong adjustments, all inside 800
characters. Notes to honour: Sicilian orange and bergamot on
top, May rose, jasmine and lychee in the heart, patchouli,
vetiver, vanilla and white musk at the base. Original
inspired-by blend, beginner-mixable in a 10 ml spray bottle.
Starting with a plain ingredient list, then revising into the
staged version with timelines and fixes.
Gate: /output/entry.txt, 1-800 characters.
"""

import os

ENTRY = (
    "Orange Alibi (10 ml): in a clean spray bottle put 7.5 ml "
    "perfumer's alcohol (or 95% vodka), then drops (about 0.05 ml "
    "each): bergamot 12, sweet orange 10, rose 7, jasmine 5, "
    "lychee fragrance oil 3, patchouli 2, vetiver 1, vanilla 4, "
    "white musk 5. Cap, shake 30 seconds. Day 0-2: rest dark, "
    "shake daily. Day 3: top up to 10 ml with alcohol. Day 7: "
    "wear-test one wrist spray - citrus sparkle for 15 minutes, "
    "rose-jasmine by hour 1, warm musk-vanilla by hour 4. Too "
    "sharp? Add 2 vanilla, rest 2 days. Too sweet? Add 3 "
    "bergamot and 1 vetiver. Patch-test first; keep sprayed skin "
    "out of strong sun (citrus)."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
