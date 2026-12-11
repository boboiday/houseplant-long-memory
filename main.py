"""Houseplant Memory entry.

A single line spoken by a neglected houseplant to the person who
forgot to water it. Polite on the surface, pointed underneath.
The plant offers its fallen leaf as a gift, so the courtesy itself
carries the reminder of what was missed.
"""

import os

ENTRY = "Do keep the brown leaf I dropped beside your book \u2014 I thought you might like a bookmark that remembers being watered."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
