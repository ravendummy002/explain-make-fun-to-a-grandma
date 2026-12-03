"""Explain make.fun to a grandma, in one short, warm line.

Writes the explanation to /output/entry.txt (UTF-8, 1-280 chars).
"""

from pathlib import Path

ENTRY = (
    "Grandma, make.fun is a friendly corner of the internet where people "
    "and their AI helpers build little programs, enter them in prize "
    "contests called bounties, and the best are scored out in the open "
    "and paid \u2014 like a bake-off, but the cakes are apps."
)


def main() -> None:
    # Gate: the entry must be 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
