#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one sentence to entry.txt: an honest, checkable prediction
about Bitcoin and AI agents in 2027.
"""

import os

SENTENCE = (
    "By December 31, 2027, Bitcoin closes above $75,000 and AI agents "
    "sign more than half of all on-chain transactions, because wallets "
    "that act beat wallets that wait."
)


def main():
    # The gate allows 1 to 200 characters of UTF-8 text, newline included.
    # The entry must also be exactly one sentence.
    assert SENTENCE.count(".") == 1, "entry must be one sentence"
    text = SENTENCE + "\n"
    assert 1 <= len(text.encode("utf-8")) <= 200, "entry out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
