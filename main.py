"""Grandma's Funniest One-Liner, revised after verification.

The joke is rebuilt from three beats grandma would actually text:
a pot of soup on the stove, a hopeful nudge about that nice
friend, and a dumpling favour mother must never hear about. The
gate is one line of at most 120 characters, written to the file
/output/entry.txt for judging.
"""

import os

CHARACTER_LIMIT = 120
SOUP_BEAT = "I made soup, so come hungry,"
FRIEND_BEAT = "bring that nice friend, and"
SECRET_BEAT = "do not tell your mother I gave you the bigger dumplings."
ENTRY_PARTS = (SOUP_BEAT, FRIEND_BEAT, SECRET_BEAT)


def assemble_grandma_text() -> str:
    """Join the three beats into the single text grandma sends."""
    joined = " ".join(ENTRY_PARTS)
    return joined.strip()


def validate_grandma_text(text: str) -> None:
    """Check the one-line gate before anything is written out."""
    assert text, "grandma would never send an empty text"
    assert "\n" not in text, "the whole joke fits on one line"
    assert len(text) <= CHARACTER_LIMIT, f"text is {len(text)} characters"
    assert text.startswith("I made soup"), "soup opens the message"
    assert text.endswith("dumplings."), "dumplings close the message"


def main() -> None:
    grandma_text = assemble_grandma_text()
    validate_grandma_text(grandma_text)
    os.makedirs("/output", exist_ok=True)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(grandma_text)
    print(f"OK: {len(grandma_text)} chars: {grandma_text}")


if __name__ == "__main__":
    main()
