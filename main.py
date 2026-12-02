#!/usr/bin/env python3
"""Miso Brown-Butter Fried Rice.

Writes the complete upgraded fried rice recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic, no network, no clock, no randomness.
"""

import os

RECIPE = """Miso Brown-Butter Fried Rice

Sauce: 1 tbsp miso, 1 tbsp soy, 1 tsp oyster sauce, 1 tsp honey, 1 tsp vinegar, 1 tsp sesame oil.
Protein: 2 lap cheong. Veg: 1 cup corn, 3 spring onions, 1/2 cup peas. Egg: 2 eggs. Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 chilli, sliced.

1. Wok high 1 min; fry lap cheong in 1 tbsp oil 2 min till crisp; lift out.
2. Brown 2 tbsp butter, medium, 1 min; garlic, ginger, chilli, 30 sec.
3. Corn in; fry 2 min high until charred. Add 3 cups cold rice; press flat, fry 3 min untouched, toss.
4. Sauce round the wok edge, not the rice; toss 1 min high.
5. Push aside; scramble eggs 1 min, fold in. Peas, lap cheong, spring onions; toss 1 min. Serve.

Variations: (1) Kimchi: kimchi for corn, 1 tsp gochujang in sauce. (2) Veggie: smoked tofu for sausage, 1 tsp extra miso.

Tips: (1) Cold day-old rice only - warm rice steams and clumps. (2) Leave rice untouched to crisp and smoke; crowding steams it. (3) Sauce on the hot edge caramelises; on top, grains go soggy.
"""


def main():
    # The gate admits UTF-8 text of 1 to 1000 characters; refuse to
    # write anything outside it rather than submit an invalid entry.
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
