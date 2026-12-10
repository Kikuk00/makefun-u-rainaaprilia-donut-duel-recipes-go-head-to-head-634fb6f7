#!/usr/bin/env python3
"""Donut Duel entry: Brown-Butter Brioche Donuts with Maple Glaze & Candied Pecans.

Writes the full recipe to /output/entry.txt. Standard library only,
deterministic, no network. Gate: 1-1000 UTF-8 characters.
"""

import os

ENTRY = """Brown-Butter Brioche Donuts with Maple Glaze & Candied Pecans
Dough (12): 500g bread flour, 60g sugar, 8g salt, 7g instant yeast, 180ml warm milk (38\u00b0C), 2 eggs (100g), 60g brown butter, cooled, 1 tsp vanilla, 1L neutral oil for frying.
Glaze: 120g icing sugar, 40ml maple syrup, 15ml milk, pinch salt. Topping: 40g pecans, chopped, 15g brown sugar.
1. Brown the butter first: melt butter over medium heat 4 min until amber and nutty; cool 10 min.
2. Mix flour, sugar, salt, yeast. Add milk, eggs, vanilla; knead 8 min. Beat in brown butter; knead 7 min until smooth and stretchy (windowpane test). Rest 10 min.
3. Proof 60-75 min at 26\u00b0C until doubled. Roll 1.5cm thick, cut 8cm rings with a 3cm hole, rest 30 min until puffy.
4. Heat oil to 175\u00b0C (a bread cube browns in 60 sec). Fry 3 at a time, 60-75 sec per side, until deep golden. Drain on a rack 2 min.
5. Whisk glaze until smooth; dip warm donuts. Toast pecans with brown sugar 3 min until sticky; sprinkle on top. Eat warm. Makes 12."""

# Gate: entry must be 1-1000 characters, not only whitespace.
# The sealed scorer counts characters (not bytes); the degree sign is
# one character, so len() in Python matches the gate exactly.
# The three temperatures use the \u00b0 escape, which is one character
# each at runtime: the entry is 993 characters, 7 under the 1000 cap.
assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
