"""It defends the indefensible by sounding like a food critic instead of a dare.
Brine against sweet, crunch against cream: the fancy contrast dresses a dare up as a pairing.
The last twist is the dare turning out right, which is exactly how weird combos survive.
"""

import pathlib

# Entry for "Defend Your Weirdest Food Combo in One Line" (food-combo)
JOKE_FOOD_COMBO = "Pickles in a milkshake: the brine cuts the sweet, the cold crunches against the cream — it's a dare that tastes like it was right all along."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_FOOD_COMBO + "\n", encoding="utf-8")


main()
