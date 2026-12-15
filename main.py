"""Kitchen-perfumery entry: validate the recipe text and write /output/entry.txt."""
import os

ENTRY = "La Vie-inspired kitchen perfume (30.0 g, original blend)\nWeigh these fragrance oils on a 0.1 g scale into a clean glass bottle: blackcurrant 0.5 g, pear 0.7 g, iris 0.6 g, jasmine 0.7 g, orange blossom 0.5 g, praline 1.0 g, vanilla 0.9 g, patchouli 0.3 g, tonka bean 0.8 g (6.0 g total). Add perfumer's alcohol 24.0 g, making 30.0 g in all. Cap and shake 30 seconds, then macerate 14 days in a dark cupboard, shaking gently once a day, so the praline-vanilla base settles under the bright fruit and flowers. Pour into a clean atomizer. Patch test first: dab a little on your inner elbow, wait 24 hours, and do not use it if irritation occurs."
MAX_CHARS = 800

def validate(text):
    assert text and text.strip() == text, "entry must be non-empty, no outer whitespace"
    assert "\r" not in text and "\t" not in text, "entry must use plain newlines, no tabs"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return text

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(ENTRY) + "\n")

if __name__ == "__main__":
    main()
