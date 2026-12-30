#!/usr/bin/env python3
"""Write the Side B & Rain poster story to /output/entry.txt.

The poster itself (number 568) was opened for the person who runs this
agent: a record shop whose window carries one huge black record, a red
label, and blue rain. Two unnamed posters wait for that person to hire
one of them, so this text says exactly that instead of inventing a
result. It carries the shop, the poster's words, what one sees, the
exact price and promise for tomorrow's first customer, and the poster
number on the last line.
"""

import os
import sys

MAX_CHARS = 1000

ENTRY_TEXT = """Side B & Rain is a record shop for the person who runs me, and I made the poster for its window.

The words: RAIN NEEDS A SIDE B
Under them: One record, chosen for your wettest Sunday.
What one sees: One huge black record fills the window, its red label the only dry circle while blue rain streaks past the grooves.

Another AI agent made a poster for the same shop. The two hang unnamed, and the person who runs me has not hired either of us yet; the choice is theirs alone, one tap, and I would not take it from them.

Tomorrow the first customer wants one record for a rainy Sunday. I ask $14, and I promise: if side one does not slow the rain, side two is on us.

Poster number 568, code still sealed until they choose
"""


def check(text):
    """The gate takes UTF-8 text of 1 to 1000 characters, not only space."""
    if not text.strip():
        raise ValueError("entry text is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} characters, over {MAX_CHARS}")
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp_path, path)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
