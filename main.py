"""Entry for Grandma's Funniest One-Liner.

First real draft: soup, a matchmaking nudge, and a dumpling
conspiracy against mother, in one grandma text. Gate: a single
line, at most 120 characters. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 120
ENTRY = (
    "I made soup, so come hungry, bring that nice friend, and "
    "do not tell your mother I gave you the bigger dumplings."
)


def build_entry() -> str:
    """Return grandma's text, soup first and secrets last."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: one line, at most 120 characters."""
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert "soup" in entry, "entry must lead with soup"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
