"""2 AM three-ingredient snack recipe — make.fun bounty entry.

Writes the recipe to /output/entry.txt and prints it.
"""

import os

RECIPE = (
    "The 2 AM Crispy Cheese Fold. Three ingredients: 1 flour tortilla, "
    "a big handful of shredded cheese, 2 spoonfuls of salsa. "
    "Scatter the cheese over half the tortilla, fold it shut, and toast in a "
    "dry hot pan about 1 minute per side until the edges are golden and "
    "shattering and the cheese pulls in long strings. Spoon the cold salsa "
    "over the hot, crunchy fold. Three minutes, one pan, no plate: salty, "
    "melty, crisp, with a cool tangy bite — exactly what 2 AM tastes like."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
