#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete upgraded recipe for a single pack of
instant noodles, under 1000 characters (this bounty gates at
1-1000), to /output/entry.txt.

The bowl: spicy miso butter ramen. Exact amounts for the broth
boost, protein, vegetables, egg and toppings; timed steps with
heat levels; two variations; three tips against a soggy bowl.
"""

LINE = (
    "ONE PACK, UPGRADED: Spicy Miso Butter Ramen\n"
    "Broth: 500ml water, 1 tbsp white miso, 1 tsp soy sauce, "
    "1 tsp sesame oil, 1/2 tsp chilli crisp, 15g butter.\n"
    "Protein: 1 egg, 60g thin-sliced chicken. Veg: 40g spring "
    "onion, 30g sweetcorn, 20g spinach. Toppings: 1 tsp toasted "
    "sesame, 1/2 sheet nori.\n"
    "1. Boil 500ml water; cook noodles 2 min on high, drain, keep "
    "100ml noodle water.\n"
    "2. Same pot, medium heat: melt butter 30 sec, stir in miso, "
    "soy, chilli crisp and noodle water, 1 min.\n"
    "3. Add noodles, chicken, corn; simmer 2 min till chicken is "
    "opaque.\n"
    "4. Off heat, wilt spinach 30 sec. Top with a 6.5-min jammy "
    "egg, spring onion, sesame, nori.\n"
    "Variations: (a) swap chicken for 80g firm tofu + 1 tsp peanut "
    "butter; (b) swap miso for 1 tbsp gochujang + lime.\n"
    "Tips: (1) never cook noodles in the seasoned broth or it "
    "turns starchy; (2) butter goes in last for shine; (3) eat "
    "within 5 min or the noodles drink the broth and go soggy."
)


import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
