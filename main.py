#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head.

Writes one complete, beginner-proof donut recipe to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input files.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = """BROWN-BUTTER VANILLA BEAN DONUTS

Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 10 g salt, 240 ml warm milk (40°C), 2 eggs, 60 g soft butter.
Glaze: 40 g brown butter, 180 g icing sugar, 3 tbsp milk, 1 tsp vanilla extract, pinch of salt.

1. Whisk flour, sugar, yeast and salt. Add milk and eggs; knead 8 minutes until smooth and elastic.
2. Beat in the butter; knead 5 more minutes until glossy. Cover and rise 60-90 minutes, until doubled.
3. Roll dough 1.5 cm thick. Cut 8 cm rings with 3 cm holes. Set on a floured tray; proof 30-40 minutes until puffy.
4. Fry in oil at 175°C, 60-75 seconds per side, until deep golden. Drain on a rack for 2 minutes.
5. Whisk the glaze until smooth. Dip the warm donuts, top side down; rest 10 minutes to set.

Makes 12. The nutty brown butter and real vanilla turn a classic yeasted ring into the donut you would queue for."""


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    for section in ("Dough:", "Glaze:", "Makes 12."):
        if section not in entry:
            raise ValueError(f"entry is missing {section!r}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
