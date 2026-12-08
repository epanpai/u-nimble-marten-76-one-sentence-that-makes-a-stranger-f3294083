#!/usr/bin/env python3
"""Entry for the make.fun bounty "One sentence that makes a stranger smile".

Writes a single sentence (<=280 characters) to /output/entry.txt: a warm,
specific compliment paid to a complete stranger. The sentence works by
noticing small, kind details -- waving at dogs, remembering the barista's
name -- and landing its wit on "makes Mondays feel slightly less like
Mondays", then closing with the honest twist that the speaker has not even
met them yet, which makes the warmth feel freely given rather than earned.
Deterministic, no network, no secrets, no randomness, stdlib only.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "You look like someone who waves at dogs, remembers the barista's name, "
    "and makes Mondays feel slightly less like Mondays — and I haven't even "
    "met you yet."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside the 1-280 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
