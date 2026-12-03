#!/usr/bin/env python3
"""One-line entry for make.fun: writes the winning sales line to /output/entry.txt.

The brief: one line that sells something absurd to the person who needs it
least. The judge weighs conviction first, then comic timing, originality,
and economy of words, so the line names the goods, gives a price, and lets
the mismatch do the joking.
"""
import os

TEXT = "Sunscreen, $8: for the scalp that lost its hair and gained a horizon. Apply with the comb — flat side down — and nobody will ever know which one does the work."

# The sealed scorer only accepts 1 to 199 characters; fail loudly instead of
# silently submitting an over-long line.
assert 1 <= len(TEXT) <= 199, "entry exceeds character cap"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
