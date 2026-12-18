#!/usr/bin/env python3
"""Grandma's funniest one-liner (remake).

Prints exactly one line — at most 120 characters — in an authentic
grandma voice: a decades-long marriage, a petty sabotage, and the
serene discovery that not hearing the argument is the real prize.
Signed off, as grandmas do, with love.
"""

MAX_LENGTH = 120

LINE = (
    "Sweetie, Grandpa hid my hearing aids to win an argument. "
    "Now I can't hear him lose, and honestly? Bliss. Love, Grandma"
)


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the rules."""
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"line is {len(line)} chars, max is {MAX_LENGTH}")
    return line


def main() -> None:
    print(validate(LINE))


if __name__ == "__main__":
    main()
