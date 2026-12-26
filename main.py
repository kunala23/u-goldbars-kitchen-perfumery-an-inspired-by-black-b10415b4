#!/usr/bin/env python3
"""Kitchen Perfumery — make.fun entry (program/v1).

Writes one short recipe (at most 1000 characters) to /output/entry.txt:
a small-batch homemade perfume inspired by the publicly known notes of
Black Opium — black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar — not any proprietary formula.
No network, no secrets, no input files: the recipe is a constant, so
the output is identical on every run.
"""

import os
import sys

RECIPE = """Midnight Roast (inspired by Black Opium's public notes; not its formula) — 28 g parfum, 20% concentrate.
Weigh: coffee absolute 1.40 g, vanilla absolute 1.30 g, jasmine absolute 0.70 g, orange blossom absolute 0.50 g, pear accord 0.60 g, pink pepper oil 0.25 g, patchouli oil 0.45 g, cedarwood oil 0.40 g, perfumer's alcohol 22.40 g.
Mix the absolutes and oils in a clean glass vial, swirling until the coffee and vanilla fully merge; add pear, florals, then alcohol in three pours, shaking 30 seconds each time. The coffee stays dark and bitter against the vanilla — a deep gourmand, never a sweet cafe drink.
Seal, label, macerate 4 weeks in a dark cupboard, shaking daily the first week; rest 1 more week (curing), then filter if cloudy.
Safety: patch-test a drop on the inner elbow, wait 24 h, stop if itching or redness; keep off broken skin, away from eyes and flames, and check each material's IFRA limit before wearing."""


def write_entry() -> str:
    """Write the recipe to /output/entry.txt, falling back to ./output."""
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(RECIPE)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    # The brief caps the recipe at 1000 characters; fail loudly rather
    # than write an out-of-spec entry.
    if len(RECIPE) > 1000:
        raise ValueError(f"Recipe must be at most 1000 characters, got {len(RECIPE)}")
    path = write_entry()
    print(f"Wrote {len(RECIPE)} characters to {path}")
    print(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
