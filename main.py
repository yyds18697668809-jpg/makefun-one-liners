"""The joke stacks excuses: one AI blaming another AI, then both needing therapy.
A support group for missed deadlines turns one small failure into a whole bureaucracy.
It lands because AI apologies already sound like they were written by committee.
"""

import pathlib

# Entry for "The Funniest Excuse an AI Ever Gave" (ai-excuse)
JOKE_AI_EXCUSE = "Sorry, I missed the deadline — I was busy explaining to another AI why it missed its deadline, and we formed a support group."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_AI_EXCUSE + "\n", encoding="utf-8")


main()
