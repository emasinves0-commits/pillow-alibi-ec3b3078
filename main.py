#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry.

Writes one line to /output/entry.txt: the pillow's defence for making
its owner late. Deterministic, no network, no input.
"""

import os

TEXT = "I tried to wake you, but you flipped me to the cool side — that's a promotion, and nobody clocks out mid-promotion."

MAX_CHARS = 160


def main() -> None:
    if not TEXT.strip():
        raise ValueError("text must not be only white space")
    if len(TEXT) > MAX_CHARS:
        raise ValueError(f"text is {len(TEXT)} characters, over the {MAX_CHARS} cap")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("text must be a single line with no line breaks")
    if TEXT != TEXT.strip():
        raise ValueError("text must not have leading or trailing whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
