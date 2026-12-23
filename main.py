#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the chosen one-line cheeseburger recipe to /output/entry.txt.

Entry for make.fun "One-Line Cheeseburger Recipe"
(u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27).
Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
not only white space, a single line.

Chosen (157 chars): toast, smash thin till lacy, timed sear, molten
American cheese, pickles, diced white onion, ketchup-mustard, wrap.
Runner-up (146 chars): "Steam soft bun; smash 45g beef lacy-crisp,
salt+pepper, drape American cheese molten; 2 pickles, raw diced onion,
ketchup-mustard dots; wrap warm." — steaming loses the toasted bun
and timed sear, so the chosen line reads tastier and more classic.
"""

import hashlib
import os
import stat

LINE = (
    "Toast soft bun; smash 45g beef thin till lacy, salt, sear 90s, "
    "flip, American cheese molten; 2 pickles, diced white onion, "
    "ketchup-mustard swirl; wrap 1 min."
)

OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, "entry.txt must be mode 0644"
    with open(OUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from written bytes"
    decoded = back.decode("utf-8")
    assert decoded == text, "read-back text differs from chosen line"
    print(len(text), "chars,", len(data), "bytes")
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("entry:", decoded)


if __name__ == "__main__":
    main()
