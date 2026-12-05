"""One Pan, One Perfect Omelette — entry for make.fun bounty
u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

TEXT = """One Pan, One Perfect Omelette (serves 1, 5 min)

Ingredients: 3 eggs; 1 tbsp milk; 10 g butter + pea-sized piece to finish; 25 g grated cheese; 1 tbsp chives; 1/4 tsp salt; pepper.

Method
1. Whisk eggs, milk, salt 30 sec until streak-free; rest 1 min.
2. Heat 20 cm nonstick pan on medium 1 min. Butter in; when foam settles, swirl to coat.
3. Eggs in. Stir small circles 20 sec, shaking pan, until soft curds form.
4. Heat low. Tilt, lift edges so runny egg flows under; 30 sec, top glossy.
5. Cheese, chives on one half. Fold, slide to warm plate, rub with butter, rest 30 sec.

Variations
- Miso-mushroom: fry 60 g mushrooms in butter 2 min first; 1 tsp miso in eggs; spring onion, no cheese.
- Tomato-feta: 4 halved cherry tomatoes, 20 g feta for cheese, basil and lemon.

Tips (fluffy, golden, never rubbery)
1. Low heat after stirring: high heat squeezes water out, toughens eggs.
2. Out while the top shines; carryover heat finishes it.
3. Salt early, rest 1 min: salt relaxes proteins, curds stay tender.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
