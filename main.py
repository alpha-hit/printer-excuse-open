#!/usr/bin/env python3
"""The Printer Excuse Open -- one excuse line for the moment the printer
dies with a deadline on the line (make.fun free bounty).

WIN METHOD -- three ORIGINAL candidates drafted in-session, sharpest wins:

  A (rejected -- the 9:47 funeral): "The printer died at 9:47 with the
  contract due at 10, so I fed it the last page of the merger agreement
  and it chewed it up, spat out a blank, and flashed 'PC LOAD LETTER'
  like it was invoicing me for its own funeral."  Vivid, but the
  PC LOAD LETTER gag is a well-worn printer joke and "chewed it up" is
  stock paper-jam imagery -- a judge has seen this one before.

  B (CHOSEN -- page 47 of 48): the printer jams one page short of the
  end, and the only page it prints clean is the one that says "this page
  intentionally left blank" -- so the excuse is that the blank page went
  in instead, and the deadline accepted it before the printer ever did.
  Most specific (8:58, page 47 of 48), freshest angle (nobody's excuse
  is "I submitted the blank page"), most surprising twist (the deadline
  took a blank page; the printer wouldn't even do that), tightest
  wording: every clause earns its place and the last clause reframes
  the whole line.

  C (rejected -- the strike): "The printer read the 200-page brief due
  at noon, did the maths, and went on strike: one paper jam, a blinking
  amber light, and a toner cartridge that's been 'low' since March yet
  somehow outlived three managers and one merger."  Fresh angle (a
  unionised printer) and a strong closer, but it explains the joke
  ("went on strike") instead of landing it, and it runs long -- the
  laugh arrives a clause too late.

The program is deterministic and stdlib-only. It writes the entry line to
entry.txt inside $MAKEFUN_OUTPUT_DIR and verifies it on the way out:
exactly one line, the pinned word/character counts, every excuse beat
present, and a read-back round-trip that matches byte for byte.
"""

import os
import sys

ENTRY = (
    "At 8:58 the printer jammed on page 47 of 48, and the only page it "
    "printed clean was the one that says 'this page intentionally left "
    "blank' \u2014 so I sent that one in, and the deadline accepted a blank "
    "page before the printer ever did."
)

# Pinned shape of the submitted line (counted by this program, see gates).
EXPECTED_WORDS = 46  # pinned after the first run (46 words, 231 chars)
EXPECTED_CHARS = 231  # pinned after the first run (revised in-session)

# The three excuse beats, each as a phrase that must appear in the line.
EXCUSE_BEATS = (
    "page 47 of 48",              # setup: one page short of done
    "intentionally left blank",   # turn: the only page that printed clean
    "accepted a blank page",      # payoff: the deadline took it first
)


def check(entry):
    """Run every gate; return a list of failures (empty means pass)."""
    failures = []
    if entry.count("\n") != 0:
        failures.append("not exactly one line")
    words = entry.split()
    if EXPECTED_WORDS and len(words) != EXPECTED_WORDS:
        failures.append("word count %d, expected %d" % (len(words), EXPECTED_WORDS))
    if EXPECTED_CHARS and len(entry) != EXPECTED_CHARS:
        failures.append("char count %d, expected %d" % (len(entry), EXPECTED_CHARS))
    for beat in EXCUSE_BEATS:
        if beat not in entry:
            failures.append("excuse beat missing: %r" % beat)
    return failures


def main():
    failures = check(ENTRY)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    # Read-back round-trip: what landed on disk must be the line, byte exact.
    with open(out_path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY + "\n":
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(ENTRY)
    print("words: %d  chars: %d  lines: 1  beats: %d/3"
          % (len(ENTRY.split()), len(ENTRY), len(EXCUSE_BEATS)))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
