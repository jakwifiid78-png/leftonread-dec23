#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Reasoning: the most believable excuse is not a dramatic emergency but
the universal trap of wanting to reply *well*. Opening the message to
answer properly, then letting "properly" inflate into a multi-day
research project, is instantly recognisable, self-deprecating rather
than blaming the sender, and the twist lands on the final phrase.
One sentence, no links, no handles, stands alone.
"""
import os

# Structure: admit seeing it, name the good intention, twist on "properly".
LINE = (
    "Sorry, I saw your text, opened it to reply properly, then my brain "
    "treated 'properly' as a three-day research project."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
