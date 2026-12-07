"""Soto Ayam Lamongan - make.fun entry program.

Writes one concrete Indonesian recipe to /output/entry.txt.
Stdlib only, deterministic: the same text on every run.
"""

import os

_HEADER = "Soto Ayam Lamongan (East Java). Serves 4.\n"
_BODY = """Golden, fragrant: lemongrass steam, tender shreds, crunchy koya - as Lamongan sellers ladle it over rice at dawn.
Ingredients: 500g chicken breast; 1.5L water; 2 lemongrass, bruised; 4 kaffir lime leaves; 2cm galangal, bruised; 2 tbsp oil; 1 tsp salt; 1 tsp sugar; 100g glass noodles, soaked 10 min; 4 eggs; 100g bean sprouts; 2 spring onions, sliced; lime. Bumbu, ground: 8 shallots, 4 garlic, 3 candlenuts, 3cm turmeric, 2cm ginger, 1 tsp coriander, 1/2 tsp white pepper. Koya: 4 garlic, fried crisp + 50g shrimp crackers, pounded.
1. Boil chicken 20 min, medium heat, until cooked; cool, shred. Keep broth.
2. Fry bumbu in oil, medium heat, 5 min, stirring, until fragrant, oil separates. Add to broth with lemongrass, lime leaves, galangal, salt, sugar; simmer low 10 min.
3. Boil eggs 9 min; peel, halve. Blanch sprouts 30 sec.
4. Bowls: noodles + sprouts, ladle broth, top chicken, egg, spring onion, 1 tbsp koya each. Lime. Serve with rice, sambal.
"""


ENTRY = _HEADER + _BODY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
