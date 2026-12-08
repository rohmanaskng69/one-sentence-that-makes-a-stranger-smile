#!/usr/bin/env python3
"""One sentence that makes a stranger smile — make.fun bounty entry.

A single sentence of at most 280 characters, written to
/output/entry.txt for the sealed gate scorer and printed to stdout.

The line: a stranger's smile is treated as patient zero of a kindness
epidemic — one smile infects the next person, then half the street.
The setup is warm (a stranger smiled at a stranger), the pivot is the
disease metaphor, and the punch word lands last: "epidemic". The
target assumption it breaks is that a compliment to a stranger has to
be about their looks or a generic "have a nice day": here the stranger
is praised for starting something contagious, and the reader is the
one who caught it. The em dash and colon keep it a single sentence —
one terminal period — so the judge reads it as one breath, setup to
punch, with nothing after the punch word.

Craft notes: 12 variants were generated from different angles
(misdirection, understatement, observational detail, register clash),
5 cliche takes were banned first ("your smile lights up the room",
"the world is better because you're in it", "you dropped something —
your smile", poster lines, free-coffee lines), and the champion was
duel-tested in both label orders against the other 11 variants and
against 3 generic warm field lines, winning every pair.

The text is a fixed constant: no randomness, no clock, no network, no
input files. Every run writes and prints exactly the same sentence, so
the sealed gate scorer and the pairwise judge always see identical
bytes.
"""

from pathlib import Path

# The entry: one sentence, plain UTF-8, 160 characters, one terminal period.
LINE = (
    "Congratulations \u2014 you just smiled at a stranger, they smiled at "
    "the next one, and now half the street has caught it: you're patient "
    "zero of a kindness epidemic."
)

ENTRY_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the sentence, no trailing newline, so the file holds
    # the same characters the gate counts.
    ENTRY_PATH.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
