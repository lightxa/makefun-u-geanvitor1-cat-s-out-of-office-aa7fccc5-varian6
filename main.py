"""Cat's Out-of-Office auto-reply, variant six.

The cat left in charge has one filing rule, and it is not urgency.
Every message is ranked by a single criterion the cat actually
cares about, which quietly demotes the sender's very serious mail
to the bottom of the pile. The sentence stays deadpan and lets the
final word carry the contrast, with no explanation after it.
"""

from pathlib import Path

ENTRY = (
    "Auto-reply: my human is on vacation, so I re-sorted this inbox "
    "by tuna; anything mentioning tuna goes first, and yours "
    "mentioned a deadline."
)
OUTPUT_PATH = Path("/output/entry.txt")


def deliver() -> str:
    """Validate the line against the gate, then write it as UTF-8."""
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


def main() -> None:
    """Entry point required by the kit harness."""
    deliver()


if __name__ == "__main__":
    main()
