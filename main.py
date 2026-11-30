#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (falls back to ./output/entry.txt when /output is
not writable, e.g. during a local test run).
"""

import os

RECIPE = """THE 1 KG HIGH-PROTEIN DONUT

Flour 1 kg high-protein, instant yeast 11 g, sugar 120 g, salt 15 g, 2 eggs (about 100 g), butter 80 g, warm milk 600 ml. 60% hydration keeps the dough soft.

Mix flour, yeast, sugar and salt. Add milk and eggs, knead 10 to 12 minutes until smooth and elastic. Knead in the butter and work 5 minutes more. Rest 15 minutes so the strong flour relaxes.

Roll 1.5 cm thick and cut rings. Cover and proof 1 hour 45 minutes at about 28C until doubled. Fry in oil at 170 to 175C, 2 to 3 minutes a side, until deep golden. Drain on a rack so the bottoms stay crisp.

Vanilla glaze: 200 g icing sugar, 4 tablespoons milk, a splash of vanilla. Chocolate glaze: 150 g dark chocolate melted with 30 g butter, dipped warm, then sprinkles.

Three tips. Keep the oil at 170C or above, or the donuts drink it and turn greasy. Never rush the proof, a full rise keeps them light. Eat the same day, or warm 10 seconds to bring back the soft crumb."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
