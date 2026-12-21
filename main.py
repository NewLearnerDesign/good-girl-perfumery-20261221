#!/usr/bin/env python3
"""Good Girl inspired kitchen perfumery recipe, 1000 chars max.

Judge-first: only the public notes (almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao, vanilla), grams for each,
beginner mixing/maceration, curing time, patch-test safety.
Writes entry.txt into the grader output dir when set.
"""
import os

RECIPE = (
    "GOOD GIRL, INSPIRED (10 g test batch, not the original formula)\n"
    "Almond oil 0.6 g, coffee absolute 0.5 g, tuberose absolute 0.8 g, "
    "jasmine sambac absolute 0.7 g, tonka bean absolute 0.9 g, cacao "
    "absolute 0.5 g, vanilla absolute 1.0 g, perfumer's alcohol 5.0 g.\n"
    "Mix: stand the absolutes in lukewarm water until "
    "pourable, weigh each into the alcohol, cap and shake 1 minute. "
    "Macerate dark and cool 14 days, shaking daily; rest 3 more days, "
    "then strain through a coffee filter into a spray bottle. Cure "
    "another 7 days before judging the scent.\n"
    "Safety: patch-test one spray on the inner elbow, wait 24 hours, "
    "stop if it itches or reddens. Keep away from eyes, flames and "
    "children; absolutes are concentrated, so never apply undiluted."
)
assert len(RECIPE) <= 1000, len(RECIPE)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets = [os.path.join(out_dir, "entry.txt"),
                   os.path.join(out_dir, "recipe.txt")]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        targets = [os.path.join(here, "entry.txt")]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE + "\n")
        os.chmod(path, 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
