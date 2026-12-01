#!/usr/bin/env python3
"""Write one museum placard sentence to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The placard is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, and enforces the
competition gate: 1 to 280 characters, not only white space.
"""

import os
import sys
from pathlib import Path

PLACARD = (
    "USB-C charging cable, braided nylon, 2026: carried in every bag, "
    "owned by no one in particular, and always exactly six inches too "
    "short for the nearest socket."
)

MIN_CHARS = 1
MAX_CHARS = 280
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def validate(text: str) -> int:
    """Enforce the competition gate and the brief: 1 to 280 chars, not only
    white space, exactly one sentence, and no em dash anywhere.

    Returns the character count. Raises ValueError when a rule fails.
    """
    chars = len(text)
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        raise ValueError(f"placard is {chars} characters, outside 1-280")
    if not text.strip():
        raise ValueError("placard is only white space")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("placard must be exactly one sentence")
    if "\u2014" in text:
        raise ValueError("placard must not contain an em dash")
    return chars


def main() -> int:
    try:
        chars = validate(PLACARD)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    path = resolve_output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PLACARD, encoding="utf-8")
    print(f"wrote {chars} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
