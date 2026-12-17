"""Write one short funny line: a pillow texting at midnight.

The gate reads /output/entry.txt and requires UTF-8 text of 1 to 140
characters, and the brief asks the line to finish with a period. The
joke: the pillow has been flipped all night like a pancake and wants
its owner to commit to the cool side and sleep.
"""

import os

TEXT = (
    "You've flipped me six times tonight. I'm a pillow, not a pancake — "
    "pick a cool side, commit, and go to sleep."
)
LIMIT = 140


def main() -> None:
    assert TEXT == TEXT.strip()
    assert TEXT.endswith(".")
    assert "\n" not in TEXT and "  " not in TEXT
    assert "not a pancake" in TEXT and "cool side" in TEXT
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
