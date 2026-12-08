#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes one line, spoken by a CAPTCHA challenge to a human proving they
are not a robot, to /output/entry.txt.

The joke: the machine is polite, suspicious and faintly smug. It counts
the traffic lights the human found (8 of 9), reveals the 9th was only a
reflection (the twist), then announces "attempt 9 of 3" — an impossible
limit the machine invented on the spot, and keeps going anyway. The
fake-polite kicker ("we do admire your optimism") is the machine
enjoying its tiny bit of power.
Candidates weighed before picking ENTRY (all machine-voiced, <=200 chars):

1. "Your cursor moved in a perfectly straight line for 847 pixels.
   Humans wobble. Attempt 9 of 3." — fresh angle (mouse movement),
   but the wobble joke needs a beat to land.
2. "Select all the bicycles. You missed the one tattooed on the
   cyclist. Attempt 9 of 3." — concrete, but the tattoo twist is
   easy to miss on a first read.
3. "You typed the letters correctly, but your mouse moved like a
   robot. Suspiciously perfect, actually." — good suspicion, no
   escalating second beat.
4. "Congratulations, human: you found 8 of 9 crosswalks. The 9th
   was in your reflection. Attempt 9 of 3." — close, but
   "crosswalks" is less iconic than traffic lights.
5. CHOSEN: traffic lights + reflection + "attempt 9 of 3" + the
   fake-polite kicker. Concrete object, two measurable numbers
   (8 of 9, 9 of 3), twist lands on first read, and the impossible
   limit is the escalating, irreversible beat: the machine has
   already decided you failed, and it is enjoying itself.
"""

import os

ENTRY = (
    "You selected 8 of 9 traffic lights. The 9th was a reflection. "
    "Attempt 9 of 3 \u2014 we do admire your optimism."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
