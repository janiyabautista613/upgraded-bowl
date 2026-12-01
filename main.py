#!/usr/bin/env python3
"""Entry for make.fun bounty u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.

One Pack, One Seriously Upgraded Bowl.

A complete upgrade recipe for one single pack of instant noodles:
exact amounts for the broth boost, protein, vegetables, egg and
toppings, timed cooking steps with heat levels, two variations and
three tips for a bowl that stays rich, balanced and not soggy.

The inventive hook is miso-butter: white miso whisked into the
sachet broth with butter, sesame oil and a pinch of sugar gives a
glossy, savoury-sweet broth, and a jammy egg poached right in the
pot keeps it a one-pot, beginner-proof cook.

This program writes that recipe to entry.txt. No network, no
randomness, no timestamps: running it twice writes identical bytes.
"""

import os
from pathlib import Path

RECIPE = (
    "MISO-BUTTER MIDNIGHT RAMEN (1 pack)\n"
    "\n"
    "BROTH: 1 tsp white miso, 1 tsp soy, 1 tsp butter, 1/2 tsp sesame oil, "
    "1/2 tsp sugar, pinch chilli flakes.\n"
    "PROTEIN: 1 egg, 2 slices ham, torn.\n"
    "VEG: 1 spring onion, sliced; handful spinach.\n"
    "TOPPINGS: 1 tsp toasted sesame, 1 sheet nori, torn; drizzle of chilli oil.\n"
    "\n"
    "1. Boil 500 ml water on high. Add noodles and sachet; cook 2 min.\n"
    "2. Crack in egg; cook 1 min more on medium, lid on, until white sets, "
    "yolk jammy.\n"
    "3. Drain all but 250 ml water. Stir in miso, soy, butter, sesame oil, "
    "sugar, chilli until glossy.\n"
    "4. Fold in spinach 30 sec until wilted. Tip into a bowl.\n"
    "5. Top with ham, spring onion, sesame, nori. Eat at once.\n"
    "\n"
    "VARIATIONS: Fiery: swap miso for 1 tsp gochujang, squeeze of lime. "
    "Breakfast: swap ham for 2 rashers crisp bacon, fry the egg.\n"
    "\n"
    "TIPS: 1) Undercook noodles 30 sec - they finish in the broth, stay "
    "springy. 2) Keep only 250 ml water so broth stays rich, never watery. "
    "3) Top off heat so the egg stays jammy and greens stay bright."
)


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # The gate requires 1 to 1000 characters of non-blank UTF-8 text.
    # Fail loudly here rather than ever submitting an invalid entry.
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe is {len(text)} characters, must be 1-1000")
    out = output_dir() / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
