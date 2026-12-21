"""A 10 gram kitchen-perfumery sketch inspired by a stiletto icon."""

import os
from collections import OrderedDict

# Grams per 10 g batch, top notes first, base notes last.
FORMULA_GRAMS = OrderedDict(
    [
        ("almond oil", 2.0),
        ("coffee extract", 1.5),
        ("lemon zest tincture", 0.5),  # the bright stiletto click on top
        ("jasmine water", 1.0),
        ("cacao butter, melted", 2.0),
        ("vanilla bean paste", 2.0),
        ("tonka-scented sugar syrup", 1.0),
    ]
)

BATCH_GRAMS = 10.0


def check_batch(formula):
    total = round(sum(formula.values()), 6)
    if total != BATCH_GRAMS:
        raise ValueError(f"batch weighs {total} g, expected {BATCH_GRAMS} g")
    return total


def render_formula(formula):
    total = check_batch(formula)
    lines = [f"Good Girl Inspired — {total:.0f} g kitchen batch, almond to vanilla:"]
    for ingredient, grams in formula.items():
        share = grams / total * 100
        lines.append(f"- {ingredient}: {grams:.1f} g ({share:.0f}%)")
    lines.append("Warm gently, whisk glossy, rest overnight; dab on wrists, do not drink.")
    return "\n".join(lines)


def main():
    recipe = render_formula(FORMULA_GRAMS)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe + "\n")
    print(recipe)


if __name__ == "__main__":
    main()
