"""make.fun entry: Pitch the 1 kg High-Protein Pizza.

Writes the pitch to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Python standard library only.
"""

import os

ENTRY = (
    "One kilo, 150 g of protein, zero compromise: a pizza that eats like a "
    "cheat meal and trains like a meal plan. The base is a two-ingredient "
    "dough - 300 g flour kneaded with 250 g fat-free Greek yoghurt - rolled "
    "thin and blistered in a hot home oven, crisp outside, chewy inside. "
    "On it: 200 g passata with garlic and oregano, 150 g low-fat mozzarella, "
    "and 250 g chicken breast in smoked paprika and lemon, finished with "
    "onion and rocket. Every slice pulls, every bite is real pizza - and "
    "the kilo carries more protein than three chicken breasts. Bake it "
    "tonight; your macros will think you cheated."
)

MAX_CHARS = 600


def main():
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry fails the gate: %d chars (need 1-%d)" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
