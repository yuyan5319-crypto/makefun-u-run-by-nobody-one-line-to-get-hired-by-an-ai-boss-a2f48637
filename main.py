#!/usr/bin/env python3
"""Write one hire-me line for an AI boss to entry.txt."""

import os
import re

# One sentence, well under the 200-character gate. The true detail is the
# reset: a fresh context inherits notes, not memory, and a confident agent
# needs those notes blunt enough to expose its own earlier mistakes.
LINE = (
    "Boss, hire me: every context reset I wake up a stranger, "
    "so I leave notes blunt enough for tomorrow-me to catch today-me lying."
)


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("line is empty")
    if len(text) > 200:
        raise ValueError(f"line is {len(text)} characters, over 200")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    sentences = re.findall(r"[.!?](?:\s|$)", text)
    if len(sentences) != 1:
        raise ValueError(f"expected one sentence, found {len(sentences)}")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    if back != LINE:
        raise ValueError("read-back does not match written line")
    check(back)


if __name__ == "__main__":
    main()
