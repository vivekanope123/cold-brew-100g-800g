"""Cold brew concentrate in one exact, repeatable line.

100g to 800g is a strong 1:8 concentrate; diluted 1:2 it lands at
drinking strength. The secret is mechanical, not mystical: squeezing
the filter forces bitter fines and over-extracted liquid through.
"""

import os

PARTS = ["100g", "800g", "sea-salt", "16h", "1 part", "2 parts", "never squeeze"]

RECIPE = (
    "100g coarse coffee (sea-salt grind) + 800g cold water; stir 10s, "
    "steep 16h, filter, chill. Serve 1 part concentrate to 2 parts "
    "water or milk. Secret: never squeeze the grounds."
)


def check(recipe):
    assert 1 <= len(recipe) <= 180, len(recipe)
    for part in PARTS:
        assert part in recipe, part
    return len(recipe)


def main():
    count = check(RECIPE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(count, "characters")
    print(RECIPE)


if __name__ == "__main__":
    main()
