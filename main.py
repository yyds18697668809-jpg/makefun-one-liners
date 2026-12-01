"""The excuse works by blaming the calendar instead of the person who missed it.
Deadlines feel fixed, so picturing one quietly sneaking off on its own is instantly absurd.
It is funny because everyone has wanted the due date to be the unreliable one.
"""

import pathlib

# Entry for "The Funniest Deadline Excuse" (deadline-excuse)
JOKE_DEADLINE_EXCUSE = "I didn't miss the deadline, the deadline moved without telling me."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_DEADLINE_EXCUSE + "\n", encoding="utf-8")


main()
