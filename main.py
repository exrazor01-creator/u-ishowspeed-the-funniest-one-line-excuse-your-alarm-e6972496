"""Alarm Clock Excuse entry, in the clock's own voice. Gate: 1-200.

Candidates:
1. "You threw me across the room Tuesday; today I chose peace,
   silence, and plausible deniability." -- a grudge with a legal
   defense; the clock has clearly been keeping score.
2. "I rang at seven, you called me a liar in your sleep, so I let
   the snooze button raise you." -- funny, slightly busier.
3. "My battery died of embarrassment at your 7 a.m. face." -- mean
   without a story.
Winner: 1. Tuesday makes it personal; deniability makes it funny.
"""

LINE = (
    "You threw me across the room Tuesday; today I chose peace, "
    "silence, and plausible deniability."
)
MAX_CHARS = 200


import os


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
