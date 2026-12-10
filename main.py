"""Write an original donut recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13 stdlib only. No arguments, no network, no randomness,
no timestamps: the output is byte-identical on every run.
"""

import os

RECIPE = """Vanilla Glazed Donuts (makes 12)

Dough: 315 g bread flour (2 1/2 cups), 7 g instant yeast (2 1/4 tsp), 50 g sugar (1/4 cup), 6 g fine salt (1 tsp), 120 ml whole milk warmed to 38 C (1/2 cup), 2 large eggs (100 g), 50 g unsalted butter, softened (3 1/2 tbsp). Frying: 1 L neutral oil.

1. Whisk flour, yeast, sugar and salt in a large bowl. Add the warm milk and eggs; stir to a shaggy dough.
2. Knead in the butter a little at a time, 8 minutes, until smooth and elastic.
3. Cover and rise 60-90 minutes until doubled in size.
4. Roll to 1.5 cm thick. Cut 8 cm rings with a 3 cm hole; gather and re-roll scraps once.
5. Rise 30-40 minutes until puffy; a gentle poke should spring back slowly.
6. Heat the oil to 175 C. Fry 3 at a time, 60-75 seconds per side, until deep golden. Drain on a rack 2 minutes.

Glaze: whisk 120 g powdered sugar, 30 ml milk and 1/2 tsp vanilla until smooth. Dip the warm donuts, let the glaze set 10 minutes. Best eaten within 4 hours.
"""


def validate(text: str) -> None:
    """Self-check the recipe against the competition gate before writing."""
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    text.encode("utf-8")  # raises if not valid UTF-8
    lowered = text.lower()
    assert "glaze" in lowered, "recipe must include a glaze section"
    assert any(str(t) in text for t in (38, 175)), "recipe must give a temperature"


def main() -> int:
    validate(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if out_dir.endswith(".txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = RECIPE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
