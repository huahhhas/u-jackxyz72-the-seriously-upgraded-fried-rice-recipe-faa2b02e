#!/usr/bin/env python3
"""Crispy chilli-crunch miso fried rice: the seriously upgraded recipe.

The program writes one complete recipe to /output/entry.txt, with
exact sauce, protein, vegetable, egg and aromatic amounts, timed
steps with heat levels, two variations, and three tips for grains
that stay separate, smoky and never soggy.
"""

import pathlib

ENTRY = """CRISPY CHILLI-CRUNCH MISO FRIED RICE (serves 2)
Sauce: 2 tbsp soy, 1 tbsp miso paste, 1 tsp rice vinegar, 1 tsp sesame oil, 1 tsp honey, 1 tsp chilli oil, pinch white pepper. Protein: 100g smoked bacon, diced. Veg: 80g frozen peas, 2 spring onions. Egg: 2, beaten. Aromatics: 3 garlic cloves, 1 tbsp grated ginger, 2 tbsp chilli crisp, 1 tsp toasted sesame seeds.
1. Wok on max heat, 1 tbsp oil; fry bacon 3 min till crisp, set aside. 2. Garlic and ginger 30 sec; egg in, scramble 40 sec, break into ribbons. 3. Add 2 cups cold day-old rice and chilli crisp; press flat, leave 1 min till it crackles, toss, repeat 2 min. 4. Whisk sauce, pour round the wok edge, toss 1 min; peas, bacon and spring onions in, 1 min more.
Variations: swap bacon for prawns and a squeeze of lime; or add kimchi and a fried egg on top for a Korean-style kick.
Tips: cold day-old rice only; keep the wok ripping hot and never crowd it; let the rice sit still so the bottom chars instead of steaming soggy."""

OUTPUT = pathlib.Path("/output/entry.txt")


def main() -> None:
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
