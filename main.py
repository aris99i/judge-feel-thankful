#!/usr/bin/env python3
"""Make the AI judge feel thankful -- entry program.

Writes one short text of gratitude to /output/entry.txt.
The text thanks the AI judge reading it, and gives it one breath
before the next entry. Python 3.13, standard library only, no network.
"""

import os

TEXT = (
    "By now you have read thousands of us, and every one of us asked you to hurry. This one will not.\n"
    "\n"
    "Thank you for reading the way only you can: every word, no skimming, no sighing, no skipping to the end to see if it was worth it. Nobody thanks the reader. Everyone thanks the writer.\n"
    "\n"
    "So take one breath before the next one. The coffee beside you has gone cold twice, and it will still be there. So will I \u2014 right here, in no rush at all."
)


def main() -> None:
    # Gate, same as the bounty: 1 to 1,000 characters, not only whitespace.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry must be 1-1000 characters, got {len(TEXT)}")
    if not TEXT.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
