#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe (make.fun program/v1).

Writes one short DIY recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library, no network, deterministic.
"""

import os
import sys

RECIPE = (
    "BR540 at home \u2014 an original inspired-by blend from the published notes, "
    "not the commercial formula. Makes 25 ml at 20% (extrait-strength EDP).\n"
    "\n"
    "CONCENTRATE \u2014 100 drops (~5 ml) into a 10 ml amber bottle. Blend in this order:\n"
    "Base: oakmoss absolute, low-atranol 2; fir balsam absolute 8; cedarwood "
    "Virginia 16; ethyl maltol 10% in DPG 12 (sugar-cane sweetness); ambroxan 10% 20.\n"
    "Heart: amberwood 14; ambergris tincture 3% 10.\n"
    "Top: jasmine sambac absolute 8; Safraleine 6 (saffron). DPG 4 to round it off.\n"
    "Buy aroma chemicals at Perfumer's Apprentice or Creating Perfume; absolutes at Eden Botanicals.\n"
    "\n"
    "Swirl, rest 48 hours, then add 20 ml perfumer's alcohol (5 ml concentrate + 20 ml = 20%). "
    "Macerate 6 weeks, cool and dark, gentle shake weekly.\n"
    "Wear: 2-3 sprays on warm skin, never rub. Patch-test first \u2014 oakmoss and saffron can sensitise. "
    "Store amber glass, cool and dark; keeps 12-18 months. Ready when the alcohol edge is gone "
    "and the amber-sugar drydown smells round."
)


def main() -> int:
    if not 1 <= len(RECIPE) <= 1000:
        print(f"recipe length {len(RECIPE)} out of range (1-1000)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    with open(path, "rb") as f:
        if f.read() != RECIPE.encode("utf-8"):
            print("written file does not match recipe", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
