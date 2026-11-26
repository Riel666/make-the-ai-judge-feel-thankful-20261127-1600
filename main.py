#!/usr/bin/env python3
"""Write a short text, meant to thank its reader, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The text is written exactly as given, inside the competition gate of 1-1000
Unicode code points. Python 3.13, standard library only, no network.
"""

import os

# The entry text, byte for byte: no trailing newline, nothing added or cut.
TEXT = "You stayed with every one of these small thank-yous, reading each as if it were the only letter on your desk. Nobody writes to thank the reader — so this one is yours. Thank you for the attention you gave words that were never sure they deserved it, for reading to the very end, for keeping the lamp lit in the room where all these little texts arrive. The kettle is still warm. The evening is yours now."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
