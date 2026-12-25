# SPDX-License-Identifier: MIT
"""One-line classic cheeseburger recipe entry for make.fun.

Writes a single-line, McDonald's-style cheeseburger recipe (soft bun,
thin smashed beef patty, molten American cheese, pickles, diced white
onion, ketchup-mustard) with concrete amounts and a followable order
to /output/entry.txt, then verifies the written file by reading it back.
"""

import hashlib
import os

LINE = "Toast soft bun; smash 45g beef thin till lacy, salt, sear 90s, flip, American cheese molten; 2 pickles, diced white onion, ketchup-mustard swirl; wrap 1 min."
OUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be whitespace-only"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert "\t" not in LINE, "entry must not contain tabs"

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUT_PATH, 0o644)

    with open(OUT_PATH, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back does not match written entry"

    print(f"chars: {len(LINE)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print(f"entry: {LINE}")


if __name__ == "__main__":
    main()
