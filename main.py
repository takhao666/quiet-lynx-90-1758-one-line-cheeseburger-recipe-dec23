#!/usr/bin/env python3
"""One-line cheeseburger recipe.

The method reads as a single sentence, but it is stored as
short fragments so every step stays easy to adjust. The joined
line is written to entry.txt in the output directory.
"""

import os

# One cooking step per fragment; spaces join them back up.
STEPS = [
    "Smash 150 g of cold 80/20 beef paper-thin",
    "in a ripping-hot dry cast-iron pan,",
    "salt and pepper the raw top,",
    "cook 90 seconds until the edges go lacy,",
    "scrape-flip once,",
    "add American cheese,",
    "splash in water,",
    "lid 30 seconds to steam-melt,",
    "then land it on a warm butter-toasted potato bun",
    "with 2:1:1 mayo-ketchup-mustard,",
    "pickles, onion and lettuce —",
    "rest a minute,",
    "eat over the sink.",
]

ENTRY = " ".join(STEPS)


def store_entry() -> None:
    """Save ENTRY under MAKEFUN_OUTPUT_DIR when possible."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


def main() -> None:
    assert 1 <= len(ENTRY) <= 400, len(ENTRY)
    store_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
