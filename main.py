"""Houseplant Memory entry: one passive-aggressive line from a neglected plant.

The program writes the chosen note to /output/entry.txt (or $OUTPUT_PATH)
and prints it. Deterministic, stdlib only, no network, no randomness.
The note stays polite on the surface while the plant's dry soil and
brown-edged leaves do the accusing, so the guilt lands without a complaint.
"""

import os

ENTRY = "No rush at all \u2014 I'll just sit here with my dry soil and brown-edged leaves, quietly admiring how well you remember everything except me."


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(line))
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
