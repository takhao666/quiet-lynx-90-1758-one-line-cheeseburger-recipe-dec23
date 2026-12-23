#!/usr/bin/env python3
"""One-line cheeseburger recipe: the whole method in a single sentence.
Writes the line (<=400 characters) to entry.txt in the output directory."""

import os

ENTRY = 'Smash 150 g of cold 80/20 beef paper-thin in a ripping-hot dry cast-iron pan, salt and pepper the raw top, cook 90 seconds until the edges go lacy, scrape-flip once, add American cheese, splash in water, lid 30 seconds to steam-melt, then land it on a butter-toasted potato bun with 2:1:1 mayo-ketchup-mustard, pickles, onion and lettuce — rest a minute, eat over the sink.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 400, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
