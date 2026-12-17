import os

ENTRY = """MIDNIGHT PEANUT NOODLES — 10 min, 1 pan, serves 1
Silky, salty-sweet, chilli-warm, from a bare cupboard.

YOU NEED
85g instant noodles (save seasoning for soup)
80g frozen peas
2 tbsp peanut butter : 1 tbsp soy sauce : 2 tsp rice vinegar/lemon
1 tsp sugar/honey, 1 tsp chilli oil/flakes
1 small garlic clove grated (or 1/4 tsp garlic powder)
45ml (3 tbsp) hot noodle water, plus extra

METHOD
1. Whisk peanut butter, soy, vinegar, sugar, chilli, garlic in your eating bowl; it will look stiff.
2. Boil noodles in 750ml water, 3 minutes; add peas for last 60 seconds.
3. Whisk 45ml noodle water into bowl to a glossy, pouring-cream sauce.
4. Drain, tip into bowl, toss 30 seconds until strands shine. Eat now.

PRO TIP: Sauce first, in the bowl — hot starchy water emulsifies peanut butter; cold water makes it seize. Too thick? Add noodle water 1 tbsp at a time. No peas: 80g sweetcorn, or spinach wilted in the noodles' heat.
"""

def main():
    try:
        if os.path.isdir("/output"):
            path = "/output/entry.txt"
        else:
            os.makedirs("./output", exist_ok=True)
            path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
