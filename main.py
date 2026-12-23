#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Word for Your Wi-Fi Speed Right Now".

Writes one word for the Wi-Fi speed, followed by a punchy note of eight
words or fewer, to /output/entry.txt (180 characters or fewer overall).
The word is "Archaeological": the note turns slow loading into a dig site,
so the image snaps in at once. Offline, deterministic, stdlib only.
"""

import hashlib
import os
import sys

LINE = "Archaeological: every page arrives like a fossil, eventually."
MAX_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100


def check(line: str) -> None:
    """Fail loudly if the entry breaks the bounty's own rules."""
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    word, sep, note = line.partition(": ")
    assert sep, "one word, then a note after a colon"
    assert len(word.split()) == 1, "the speed must be one word"
    assert len(note.split()) <= MAX_NOTE_WORDS, "note over eight words"
    assert len(note) <= MAX_NOTE_CHARS, "note over 100 characters"
    assert "fossil" in note and note.endswith("eventually."), "image + late turn"


def main() -> int:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data, "read-back mismatch"
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {out}")
    print("sha256", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
