"""The One-Sentence Office Joke-Off — make.fun entry.

A program in the program/v1 harness pattern: it writes one original joke
about office life in exactly one sentence, under 200 characters, as plain
text to /output/entry.txt. One idea, one turn: the stand-up is so long the
weekend ends inside it and the next stand-up is already due — the meeting
loops back on itself. 133 bytes. The output is fixed text: no randomness,
no network, no input files, so two runs produce the same file.
"""

# Champion-standard check (2026-12-07, measured by running main.py):
# artifact = 133 bytes, 1 line, inside the winners' 67-252 B range and
# the rank-1 band 106-198 B. One idea (the endless stand-up), one turn
# (next Monday's stand-up is already due), exactly one sentence.

import os

ENTRY = "Our Monday stand-up is so long that by the time everyone has shared their weekend, it is already time to plan next Monday's stand-up."

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be exactly one sentence"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local run without a writable /output: mirror it next to the program.
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
