#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — make.fun entry (program/v1).

Writes one line, a deadpan pitch for a completely useless everyday
invention, to /output/entry.txt, then validates the competition gate
(UTF-8 text, 1-200 characters, not only whitespace) and reads the file
back to confirm.

The pitch itself is the joke twice over: the KeyFinder 5000 finds your
keys in seconds, then hides them somewhere even better, because a gadget
that works once is a gadget you never buy twice. Planned obsolescence,
sold to investors as a feature — the pitch logic is the scam.

Stdlib only. No network, no secrets, no input files.
"""

import os

ENTRY = (
    "Investors, meet the KeyFinder 5000: it finds your keys in seconds, "
    "then hides them somewhere even better, because a gadget that works "
    "once is a gadget you never buy twice."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The entry text below is fixed: one line, 171 chars, plain ASCII.
# The gate re-checks length on every run, so any future wording change
# must stay inside 1-200 chars or the program refuses to write.


def main() -> None:
    # Gate check on the line itself before anything touches the disk.
    if not isinstance(ENTRY, str):
        raise SystemExit("entry is not text")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate needs 1-200")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if any(ord(ch) > 127 for ch in ENTRY):
        raise SystemExit("entry must be plain ASCII")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read it back and confirm byte-for-byte what the gate will see.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if text != ENTRY:
        raise SystemExit("written file does not match the entry")
    if len(raw) != len(ENTRY.encode("utf-8")):
        raise SystemExit("written bytes do not match the entry")
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit("written file fails the gate")
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
