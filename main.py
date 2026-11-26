#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes one funny line (under 200 characters) pitching a terrible pizza
topping to /output/entry.txt.
"""

import os

ENTRY = (
    "New topping: pickled herring on marshmallow. Twelve customers ordered it; "
    "eleven asked for a refund, and the twelfth asked for the recipe "
    "\u2014 for his worst enemy."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
