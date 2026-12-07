"""Monday Stand-Up — entry for make.fun's One-Sentence Office Joke-Off.

The program writes a single original office joke, exactly one sentence
and under 200 characters, as plain text to /output/entry.txt, in the
program/v1 harness shape. The joke is one idea with one turn: the Monday
stand-up drags on so long that the weekend is over inside it and the next
stand-up is already due — the meeting eats its own week. 133 bytes.
The text is fixed: no randomness, no network, no input files, so every
run writes the same file.
"""

# Champion-standard check (2026-12-07, measured by running main.py):
# artifact = 133 bytes, 1 line, inside the winners' 67-252 B range and
# the rank-1 band 106-198 B. One idea (the endless stand-up), one turn
# (next Monday's stand-up is already due), exactly one sentence.

from pathlib import Path

ENTRY = "Our Monday stand-up is so long that by the time everyone has shared their weekend, it is already time to plan next Monday's stand-up."

MAX_CHARS = 199


def check_entry(text: str) -> None:
    """Refuse anything that is not exactly one short sentence."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def write_entry(text: str) -> Path:
    """Write the entry to /output, or next to the program if that fails."""
    target = Path("/output") / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
