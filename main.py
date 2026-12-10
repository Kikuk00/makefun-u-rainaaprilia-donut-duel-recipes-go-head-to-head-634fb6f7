#!/usr/bin/env python3
"""Brown-Butter Brioche Donuts with Maple Glaze & Candied Pecans.

Writes the recipe to /output/entry.txt. Python 3.13, standard library
only, deterministic, no network access.
"""

import os

ENTRY = """Brown-Butter Brioche Donuts with Maple Glaze & Candied Pecans (Makes 12)

Dough: 500g bread flour, 60g sugar, 8g salt, 7g instant yeast, 180ml warm milk (38°C), 2 eggs (100g), 60g brown butter, cooled, 1 tsp vanilla, 1L neutral oil for frying.
Glaze: 120g icing sugar, 40ml maple syrup, 15ml milk, pinch of salt.
Topping: 40g pecans, chopped, 15g brown sugar.

1. Brown the butter: melt on medium heat 4 min until amber and nutty; cool 10 min.
2. Mix flour, sugar, salt and yeast. Add milk, eggs and vanilla; knead 8 min. Beat in the brown butter and knead 7 min more until smooth and windowpane-ready. Rest 10 min.
3. Proof 60-75 min at 26°C until doubled.
4. Roll 1.5cm thick. Cut 8cm rings with a 3cm hole. Rest 30 min until puffy; reroll scraps once.
5. Heat oil to 175°C. Fry 3 at a time, 60-75 sec per side, until deep golden. Drain on a rack 2 min.
6. Whisk glaze smooth; dip warm donuts.
7. Toast pecans with brown sugar 3 min until sticky and fragrant, then sprinkle on top. Eat warm."""

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
