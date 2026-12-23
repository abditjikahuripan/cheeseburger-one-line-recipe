#!/usr/bin/env python3
"""One-line McDonald's-style cheeseburger recipe, 156/160 chars.

Classic markers all present: toasted bun, thin smashed salted
patty, American cheese, pickle, diced onion, ketchup, mustard.
The differentiator most lines skip: wrap it a minute so it steams
itself soft, the fast-food finish that makes it taste like the
real thing instead of a home burger listing ingredients.
"""
import os

TEXT = (
    "Toast bun, smash thin salted patty till edges lace, melt "
    "American cheese, add pickle, diced onion, ketchup, mustard; "
    "wrap 1 min so it steams soft and melty."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
