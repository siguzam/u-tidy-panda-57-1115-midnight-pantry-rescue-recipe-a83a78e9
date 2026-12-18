import os

CARD = """MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA & EGG SKILLET (serves 1-2, 15 min)
Ingredients: 1 can chickpeas (240 g drained), 2 eggs, 1 tbsp oil,
1 tsp smoked paprika, 1/2 tsp cumin, 1/2 tsp salt, 1 clove garlic
(or 1/4 tsp garlic powder), 1 tbsp tomato paste, 60 ml water,
chilli flakes and lemon juice or vinegar to finish.
Ratio to remember: 240 g chickpeas : 2 eggs : 1 tbsp oil : 60 ml water.
Method:
1. Pat chickpeas dry; fry in hot oil 6-7 min, shaking once, until crisp.
2. Stir in spices, garlic and tomato paste; cook 1 min until brick-red.
3. Add water, simmer 2 min to a glossy sauce; season with salt.
4. Make two wells, crack in the eggs, cover and cook 3-4 min until
   whites set but yolks still run.
5. Finish with chilli flakes and a squeeze of lemon; eat from the pan
   with toast, rice or a tortilla for scooping.
Pro tip: dry chickpeas crisp, wet ones steam - that paper-towel minute
turns a midnight snack into a proper meal."""


def check(text):
    assert 600 <= len(text) <= 950, len(text)
    assert text.strip() == text
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(CARD))
    print(len(CARD), "chars")


if __name__ == "__main__":
    main()
