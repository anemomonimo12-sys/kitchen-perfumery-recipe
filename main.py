#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe — entry program.

Writes the entry text to /output/entry.txt. Standard library only,
no network and no randomness, so every run is byte-identical.
"""

import os

ENTRY = "La Vie-inspired kitchen perfume (30.0 g, original blend)\nWeigh these fragrance oils on a 0.1 g scale into a clean glass bottle: blackcurrant 0.5 g, pear 0.7 g, iris 0.6 g, jasmine 0.7 g, orange blossom 0.5 g, praline 1.0 g, vanilla 0.9 g, patchouli 0.3 g, tonka bean 0.8 g (6.0 g total). Add perfumer's alcohol 24.0 g, making 30.0 g in all. Cap and shake 30 seconds, then macerate 14 days in a dark cupboard, shaking gently once a day, so the praline-vanilla base settles under the bright fruit and flowers. Pour into a clean atomizer. Patch test first: dab a little on your inner elbow, wait 24 hours, and do not use it if irritation occurs."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
