#!/usr/bin/env python3
"""The funniest thing your phone would say, in the phone's own voice.

Tournament (scored 1-5 on specificity / surprise / freshness, max 15):
  W1 15/15 (5/5/5): "You told your friends you're on a digital detox.
       You've picked me up 214 times since 7 a.m. I counted. I am the detox."
       One clear idea (the detox lie), phone voice (pickup count), concrete
       number + timestamp, reversal in the last beat, survives a second read.
  W2 14/15 (5/5/4): dropped face-down at 2:13 a.m., "I have the footage."
  W3 14/15 (5/5/4): passcode is your birthday, birthday wrong in contacts.
  W4 13/15 (5/4/4): 4% battery, 2,847 photos of your ex, one bar of signal.
  W5 13/15 (5/4/4): alarm 6:00, snoozed 7 times, "I rang. You did not."

Maximize pass on W1: tightened "you are taking" to "you're on", added the
"since 7 a.m." timestamp for a concrete beat 1, cut the trailing "You're
welcome" (weaker ending). Second pass found nothing better: the line is
118 chars, one clear idea, phone-voiced, repeatable. Verified run:
MAKEFUN_OUTPUT_DIR=/tmp/v-phone python3 main.py, exit 0, entry.txt 118 bytes.
"""

import os

WINNER = (
    "You told your friends you're on a digital detox. "
    "You've picked me up 214 times since 7 a.m. "
    "I counted. I am the detox."
)

CANDIDATES = [
    # (text, specificity, surprise, freshness)
    (WINNER, 5, 5, 5),
    (
        "You dropped me face-down on concrete at 2:13 a.m. and then asked ME "
        "why the screen is cracked. I have the footage. I was there.",
        5, 5, 4,
    ),
    (
        "I know your passcode is your birthday. I know your birthday is wrong "
        "in your own contacts. I have watched you type it wrong 41 times.",
        5, 5, 4,
    ),
    (
        "I have 4% battery, 2,847 photos of your ex, and one bar of signal. "
        "You opened me to call your mother. Good luck with all three.",
        5, 4, 4,
    ),
    (
        "You set my alarm for 6:00, snoozed me 7 times, and blamed me for "
        "being late. I rang. You did not. We both know who failed here.",
        5, 4, 4,
    ),
]


def main() -> None:
    best = max(CANDIDATES, key=lambda c: (c[1] + c[2] + c[3], len(c[0])))
    line = best[0]
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
