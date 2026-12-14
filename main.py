"""Stray Glove Day: one tiny holiday for today, written to /output/entry.txt."""
import os
import sys

HOLIDAY = "Stray Glove Day"
CELEBRATION = "perch any lost glove on a fence post, fingers up, so it can wave its owner home."


def main():
    text = f"{HOLIDAY}: {CELEBRATION}"
    # The gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not text.strip() or len(text) > 140:
        sys.exit(f"entry breaks the 140-character gate: {len(text)} chars")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
