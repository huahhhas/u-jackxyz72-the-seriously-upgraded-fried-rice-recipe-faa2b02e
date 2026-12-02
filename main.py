#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt:
exact sauce/protein/veg/egg/aromatic amounts, step-by-step cooking
with times and heat, two variations, and three tips for grains that
stay separate, smoky and never soggy.
"""

ENTRY = """SMOKY PINEAPPLE-GINGER FRIED RICE (serves 2)
Sauce: 2 tbsp soy, 1 tbsp oyster, 1 tsp fish sauce, 1 tsp sesame oil, 1/2 tsp sugar, pinch white pepper. Protein: 150g chicken thigh, diced. Veg: 100g peas and carrots, 3 spring onions. Egg: 2, beaten. Aromatics: 3 garlic cloves, 1 tbsp grated ginger, 1 red chilli, 100g pineapple chunks.
1. Wok smoking-hot, 1 tbsp oil; fry chicken 3 min till golden, set aside. 2. Garlic, ginger, chilli 30 sec; egg in, scramble 40 sec. 3. Add 2 cups day-old rice and pineapple; press flat, rest 1 min, toss, repeat 2 min. 4. Pour sauce round the wok edge, toss 1 min; peas, carrots and chicken back in, 1 min; spring onions off the heat.
Variations: swap chicken for prawns and finish with lime; or kimchi plus gochujang for a spicy sour kick.
Tips: use cold day-old rice; keep the wok ripping hot and never crowd it; let the rice sit undisturbed so it chars instead of steaming soggy."""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
