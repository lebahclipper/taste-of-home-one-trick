#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — deterministic entry writer.

The line names an Indonesian home dish and gives exactly one concrete,
doable trick: hot chicken-frying oil poured over the crushed sambal.
Sensory payoff (the hiss) doubles as the humour — it is the dinner bell.
"""

import os
from pathlib import Path

ENTRY = (
    "Sambal bawang: pour 3 tablespoons of still-sizzling chicken-frying "
    "oil over 15 crushed bird's-eye chilies, 2 garlic cloves and a pinch "
    "of salt \u2014 that first hiss is our house's dinner bell."
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def validate(text: str) -> str:
    """Enforce the gate: UTF-8, one line, 1-200 characters, non-blank."""
    text = text.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
