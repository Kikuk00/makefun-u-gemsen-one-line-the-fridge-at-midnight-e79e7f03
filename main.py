#!/usr/bin/env python3
"""One Line: The Fridge at Midnight entry.

The joke: at 12:47 the narrator opens the fridge, whispers sorry to
Marco's lasagna, which is labelled with the very specific threat
"DO NOT TOUCH, I counted the corners", and eats one corner anyway.
The deadpan payoff, "an apology is not a lock", turns the whispered
sorry into a legal loophole rather than a deterrent.

Writes exactly one sentence to /output/entry.txt (or to an optional
output directory given as argv[1], for local testing). The grader
mounts /bot read-only, so this never writes beside the script.
"""

import os
import sys

ENTRY = (
    "At 12:47 I opened the fridge, whispered 'sorry, Marco' to his lasagna "
    "labelled 'DO NOT TOUCH, I counted all 4 corners', and ate the crispiest one "
    "because an apology is not a lock."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must be non-blank"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence only"
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
