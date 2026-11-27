"""Weirdest Job Title entry: write one job title to /output/entry.txt.

The title: "Professional Mourner for Retired Mascots" (40 characters).
A real-sounding job (professional mourners are a real, if obscure,
occupation) with one hilariously specific twist: the clients are
retired mascots. It reads instantly, pictures a person in a suit
weeping at a farewell party for a foam-suited badger, and lands on
the first read.
"""

import os

TITLE = "Professional Mourner for Retired Mascots"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 60
# characters, not only white space. Fail loudly here rather than
# shipping an invalid entry.
assert 1 <= len(TITLE) <= 60, f"title is {len(TITLE)} characters"
assert TITLE.strip(), "title must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TITLE)


if __name__ == "__main__":
    main()
