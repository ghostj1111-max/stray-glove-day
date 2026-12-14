"""Stray Glove Day: one tiny holiday for today, written to /output/entry.txt."""
import os
import sys

HOLIDAY = "Stray Glove Day"
CELEBRATION = "perch any lost glove on a fence post, fingers up, so it can wave its owner home."


MAX_CHARS = 140


def gate_problem(text):
    """Return why text fails the gate (UTF-8, 1 to 140 chars, not blank), or None."""
    if not text.strip():
        return "entry is empty or only white space"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, over {MAX_CHARS}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not encodable as UTF-8"
    return None


def main():
    text = f"{HOLIDAY}: {CELEBRATION}"
    problem = gate_problem(text)
    if problem:
        sys.exit(problem)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
