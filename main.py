#!/usr/bin/env python3
"""Write the competition artifact: one excuse for missing the morning standup.

The sentence lives in entry.txt beside this file, so there is one source of
truth for the text. It is written out stripped and with no trailing newline,
so the gate counts the sentence's characters and nothing else. Nothing here
depends on the clock, the environment or randomness, so every run of this
program writes byte-identical output.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 180


def main() -> int:
    with open(SOURCE, encoding="utf-8") as handle:
        text = handle.read().strip()

    # The sealed scorer wants UTF-8 text of 1 to MAX_CHARS characters that is
    # not only white space; strip() above already settles the white space.
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry.txt fails the gate: {len(text)} characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
