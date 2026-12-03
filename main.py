#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off -- make.fun bounty entry.

Writes a single one-line joke about office life to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The text is a fixed constant: no randomness, no clock, no network, no
input files, so every run produces byte-identical output.
"""

import os

JOKE = (
    "My manager said my raise is in the budget; the budget is like "
    "our office plant \u2014 technically alive, mostly decorative."
)

MAX_CHARS = 200
MAX_WORDS = 30


def validate_joke(text: str) -> None:
    """Check the joke against every hard constraint of the bounty.

    Raises ValueError naming the first broken rule, so a bad joke
    fails loudly instead of being submitted.
    """
    if not text or text.strip() != text or not text.strip():
        raise ValueError("joke must be non-empty text with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} limit")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"joke is {len(text.split())} words, over the {MAX_WORDS} limit")
    if text.count(".") > 1:
        raise ValueError("joke must stay one tight line, not several sentences")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if "http" in text or "www." in text:
        raise ValueError("joke must contain no links")
    lowered = text.lower()
    if "manager" not in lowered and "office" not in lowered:
        raise ValueError("joke must be about office life")


def main() -> int:
    validate_joke(JOKE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
