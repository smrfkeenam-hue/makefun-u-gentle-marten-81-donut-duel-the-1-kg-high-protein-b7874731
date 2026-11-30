"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
$MAKEFUN_OUTPUT_DIR/entry.txt (1-1000 characters, no trailing newline).

The recipe is a single fixed text: exact baker's percentages for all seven
ingredients, six numbered steps with every time and temperature stated, two
topping variations, and three fail-proof tips. Nothing is read from the
network, the disk, or the environment besides the output directory.
"""

import os
from pathlib import Path

# Baking math, so the measurements check out for a judge who bakes:
#   flour 1000 g = 100% (high-protein / bread flour)
#   milk 450 g (45%) + eggs 200 g (20%) = 65% hydration, right for strong flour
#   sugar 120 g (12%), butter 100 g (10%), salt 20 g (2%), yeast 15 g (1.5%)
#   total dough ~1915 g -> 24 donuts of ~80 g each.
RECIPE = (
    "1 KG HIGH-PROTEIN DONUTS - 24 golden rings\n"
    "Flour 1000g 100% \u00b7 milk 450g 45% \u00b7 eggs 200g 20% \u00b7 "
    "sugar 120g 12% \u00b7 butter 100g 10% \u00b7 salt 20g 2% \u00b7 "
    "yeast 15g 1.5% \u00b7 vanilla 2 tsp\n"
    "1. Milk 38\u00b0C + yeast + 1 tbsp sugar, 10 min till foamy.\n"
    "2. Flour, sugar, salt + eggs, vanilla, yeast mix. Knead 8 min, "
    "rest 10 min so the strong flour hydrates, knead 6 min to windowpane.\n"
    "3. Knead in soft butter 8 min till glossy and elastic.\n"
    "4. Rise 1 hr at 26\u00b0C till doubled.\n"
    "5. Roll 1.5cm, cut 8cm rings, proof 30-45 min till puffy - "
    "poke test: springs back slowly.\n"
    "6. Fry 175-180\u00b0C, 60-90 sec per side, deep golden. "
    "Drain on a wire rack.\n"
)
RECIPE += (
    "TOPPINGS: vanilla glaze (200g icing sugar + 3 tbsp milk + 1 tsp "
    "vanilla) or cinnamon sugar (150g sugar + 2 tsp cinnamon); toss warm.\n"
    "TIPS: 1) Hold oil at 175-180\u00b0C - cooler soaks grease, hotter "
    "burns outside and leaves the centre raw; fry 3-4 at a time. "
    "2) Never over-proof: puffy, not collapsed. "
    "3) Rack, not paper - steam escapes, crust stays crisp, "
    "crumb stays soft."
)


def main() -> None:
    # The gate: entry.txt must be UTF-8 text of 1-1000 characters,
    # not only white space, with no trailing newline.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be only white space"
    assert not RECIPE.endswith("\n"), "no trailing newline"
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
