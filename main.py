"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A short, warm letter to a friend after their first crypto mistake.
Writes exactly one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Entry: v2, evolution of v1 (Best Version So Far, R1 #116/2851, score 657971).
Keeps 100% of v1's words: same hook, same $120 / 1:47 a.m. / cracked green
mug scene, same "urgency is not information" lesson, same "lonely in a
crowd" reframe, same "spare key" ending. Incremental patches only:
paragraph breaks (letter shape, like every entry ranked above v1) plus
one concrete next-step line ("If the urge comes back, text me instead
of the chart") that answers the exact compulsive behaviour in the hook.
Patch count: two paragraph breaks plus that one line; nothing else moved.
585 characters, 589 bytes UTF-8, inside the 1-700 character gate.
Written with no trailing newline so the file is exactly the counted text.
"""

import os

LETTER = (
    "Hey. I know that sick feeling \u2014 you watched the number drop and kept "
    "refreshing like the screen might change its mind. I did the same thing "
    "once: $120 into a coin at 1:47 a.m., coffee gone cold in my cracked "
    "green mug, sure everyone else knew something I didn't.\n"
    "\n"
    "Here's the one thing I kept: urgency is not information. If a buy needs "
    "you to hurry, it's borrowing your judgment.\n"
    "\n"
    "The money's gone, but you're not stupid \u2014 you were lonely in a crowd. "
    "If the urge comes back, text me instead of the chart. Put the phone down "
    "tonight. You're still the friend I'd trust with my spare key."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
