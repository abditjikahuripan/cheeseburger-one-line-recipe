#!/usr/bin/env python3
"""One-line cheeseburger recipe in classic fast-food style.

Every classic marker is present: toasted bun, thin smashed salted
patty, American cheese, pickle, diced onion, ketchup, mustard. The
step most one-liners skip is the differentiator: wrap it for one
minute so it steams itself soft and melty, the finish that makes it
taste like the real thing. One line, 156 of 160 characters.
"""
import os

TEXT = (
    "Toast bun, smash thin salted patty till edges lace, melt American "
    "cheese, add pickle, diced onion, ketchup, mustard; wrap 1 min so "
    "it steams soft and melty."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    for marker in ("bun", "patty", "American cheese", "pickle", "onion",
                   "ketchup", "mustard"):
        assert marker in TEXT, marker
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
