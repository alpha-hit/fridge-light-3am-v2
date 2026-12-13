#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. - round 2 entry.

Round 1 ranked 6118 of 6196 with a literary tiramisu/testify line, and
the neighbours around it were the same saturated cluster: evening the
edge of a dessert, blaming the cat, the cat's alibi. That whole angle
is dropped. The fridge light stays the witness, but the crime changes.

Three original candidates drafted in-session (win method):

A. CHOSEN - the cheese conspiracy. At 3:07 a.m. the last wedge of good
   cheese is hidden behind the lettuce, mislabelled as kale, and the
   hider nods at the light like an accomplice. Fresh angle (no eating,
   no dessert, no cat), concrete specifics (3:07, last wedge, lettuce,
   the exact fake label), and the twist is the nod: the witness is
   being recruited, not just watching.
B. The empty-fridge audit: opened four times, took nothing, whispered
   "we need groceries" to a pickle jar, a lone egg and 2023 ketchup.
   Relatable and specific, but "staring into an empty fridge" is a
   scene judges have seen many times; the twist is thinner.
C. The rehearsed apology: one sock, practising tomorrow's apology to
   the leftover rice, then eating the apology and leaving the rice.
   Cute, but it is still the generic eating-leftovers-at-3am line and
   the rice does not earn the punchline.

The program assembles the chosen line from its beats, verifies the
gates (one line, one sentence, word/char bounds, beat order, banned
round-1 material absent), writes it byte-exact to entry.txt in
$MAKEFUN_OUTPUT_DIR (or the current directory), reads it back, and
prints it. Standard library only, deterministic.
"""

import hashlib
import os
import sys

# The four beats, in order: hiding, fake label, nod, deal.
BEATS = (
    "At 3:07 a.m. you hid the last wedge of good cheese behind the lettuce,",
    "labelled it 'kale: do not eat',",
    "and nodded at my light",
    "like we had a deal.",
)

# Round-1 cluster material that must not come back.
BANNED = ("tiramisu", "testify", "cat", "cocoa", "lasagna", "leftovers")

MIN_WORDS = 20
MAX_WORDS = 40
MAX_CHARS = 200
# Pinned shape of the chosen line: 30 words, 145 chars, 146 bytes with
# the trailing newline, so any accidental edit fails loudly.
PIN_WORDS = 30
PIN_CHARS = 145
PIN_SHA256 = "130aa038380a56abc0c43b4e67d26450329e6e61ce3af113fe4e3dfff993c37d"


def build_line():
    """Join the beats into the single entry line."""
    return " ".join(BEATS)


def verify(line):
    """Gate the line: shape, bounds, beat order, banned material."""
    assert "\n" not in line, "entry must be one line"
    assert line.endswith("."), "entry must end with a full stop"
    assert line.count(".") == 3, "only the a.m. dots and the final stop"
    words = line.split()
    assert MIN_WORDS <= len(words) <= MAX_WORDS, len(words)
    assert len(line) <= MAX_CHARS, len(line)
    lowered = line.lower()
    for word in BANNED:
        assert word not in lowered, word
    positions = [line.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats out of order"
    assert "3:07" in line and "kale: do not eat" in line
    assert len(words) == PIN_WORDS and len(line) == PIN_CHARS
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    assert digest == PIN_SHA256, digest
    assert "  " not in line, "no double spaces"
    return len(words), len(line)


def main():
    line = build_line()
    verify(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        assert handle.read() == payload, "entry.txt read-back mismatch"
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
