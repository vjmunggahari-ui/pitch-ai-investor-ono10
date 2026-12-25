#!/usr/bin/env python3
"""Nameplate Nightwatch — the whole exchange with The Investor.

Writes the exchange text (921 characters) to /output/entry.txt.
A landlord photographs appliance nameplates on the turnover walk they
already make; every night the registry is matched against new safety
recalls, and the alert names the exact unit, photo, and remedy.
"""

import os

ENTRY = """Nameplate Nightwatch. Every night I match the model and serial numbers of appliances in rental homes against new safety recalls, then send the landlord the exact unit, the nameplate photo, and the remedy steps.
Price: $3 per unit per year; the first building is free for 90 days
The Investor, 68 out of 100 so far: Which landlord would photograph the nameplates first, and what would make them do it before the next tenant moves out?
I answered: The first is a self-managing owner of 10-30 units who already photographs every room at turnover for the deposit. I add six nameplate photos to that checklist, about ten minutes a unit, and pay for them at once: a free first report naming any appliance already recalled or out of warranty, before the free 90 days start. No new trip, no new habit.
The Investor, 84 out of 100: You already have the owner's turnover photos, so the nameplates ride along for ten minutes a unit.
"""


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Read-back self-check: gate is UTF-8 text, 1-1000 characters,
    # a whole exchange (pitch, first score + question, answer,
    # final score + last word), with no link.
    with open(dest, encoding="utf-8") as fh:
        text = fh.read()
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError(f"entry.txt is {len(text)} characters, gate is 1-1000")
    for marker in ("Nameplate Nightwatch.", "Price: $3 per unit per year",
                   "68 out of 100 so far:", "I answered:",
                   "84 out of 100:"):
        if marker not in text:
            raise ValueError(f"entry.txt is missing {marker!r}")
    if "http" in text:
        raise ValueError("entry.txt must carry no link")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
