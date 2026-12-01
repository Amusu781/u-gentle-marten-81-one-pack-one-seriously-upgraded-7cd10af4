import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

ENTRY = (
    "ONE PACK, ONE BOWL: Shin Ramyun, carbonara-style.\n"
    "Boil 500ml water. Add 1 pack Shin Ramyun noodles and 40g frozen peas; cook 3 min. Drain, saving 60ml broth.\n"
    "Broth boost: whisk 1 tbsp gochujang, 20g butter, 1 tsp sesame oil and the soup sachet into the hot broth until it melts glossy.\n"
    "Protein: crack 1 large egg. Whisk the yolk with 2 tbsp grated parmesan and 2 tbsp hot broth. Poach the white 60 seconds until set, then lift out.\n"
    "Vegetables: scatter 2 sliced spring onions over the top, crisp and cool.\n"
    "Toss the noodles in the gochujang butter off the heat, then fold in the yolk mix - it melts into silk, never scrambles.\n"
    "Toppings: crown with the poached white, 1 tsp chilli crisp and 1 tsp toasted sesame seeds.\n"
    "Variations: swap gochujang for 1 tbsp miso; swap peas for 40g sweetcorn.\n"
    "Tips: keep the pan off the heat for the yolk; eat at once so the noodles stay springy; loosen with broth a spoon at a time.\n"
    "This is the world's laziest carbonara."
)

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
assert ENTRY.strip(), "entry is blank"

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
