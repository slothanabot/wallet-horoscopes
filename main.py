#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry (account B).

Writes one horoscope line, at most 20 words, forecasting next week
for a crypto wallet, to entry.txt. Pure Python 3 stdlib, no network,
no reads outside this repository, deterministic.
"""

import os

HOROSCOPE = (
    "Next week, your portfolio will watch its stablecoin wobble, "
    "its meme coin moon Tuesday, then face-plant by Thursday."
)


def main():
    line = HOROSCOPE.strip()
    assert line, "horoscope must not be empty or only whitespace"
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1-140 chars"
    assert len(line.split()) <= 20, f"{len(line.split())} words exceeds 20"
    assert "\n" not in line, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars, {len(line.split())} words to "
          f"{os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
