#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Libre recipe for one 10 g bottle.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13 standard library only; no clock, no randomness, no network, so
every run writes byte-identical output.

Run it outside the grader with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
"""

import os
import sys

# One small bottle: 1.50 g of fragrance materials (15%) in 8.50 g of
# perfumer's alcohol = 10.00 g total. Lavender carries both the top and the
# heart, as in Libre's public notes, so it is the largest single material.
RECIPE = """Lavender Hour - inspired-by Libre, one 10 g bottle

Weigh into a clean glass bottle (0.01 g scale):
Top: mandarin oil 0.18 g, blackcurrant bud absolute 0.04 g, petitgrain oil 0.10 g.
Heart: lavender oil 0.35 g, orange blossom absolute 0.20 g, jasmine absolute 0.14 g.
Base: white musk 0.22 g, vanilla absolute 0.12 g, cedarwood oil 0.10 g, ambergris accord 0.05 g.
Carrier: perfumer's alcohol 8.50 g (10.00 g total).

Mix: add base, then heart, then top to the alcohol; cap and roll gently 1 minute. Rest 24 hours, then macerate 2 weeks in a dark cupboard, rolling daily. Citrus sparkles first, lavender and orange blossom glow in the middle, musk-vanilla-cedar lingers.

Safety: patch-test one drop inside the elbow, wait 24 hours before wearing; skip broken skin, keep from eyes and flames.
"""

CHAR_CAP = 800


def main() -> int:
    text = RECIPE
    if not 1 <= len(text) <= CHAR_CAP or not text.strip():
        raise SystemExit(f"recipe is {len(text)} characters, cap is {CHAR_CAP}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"main.py: wrote {len(text)} character entry.txt", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
