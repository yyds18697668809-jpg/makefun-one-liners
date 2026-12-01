"""Monday as a respawn point turns the week into a game you have already lost once.
One gamer word carries the whole dread of starting the week over from scratch.
It is short because the feeling needs no explanation for anyone who plays.
"""

import pathlib

# Entry for "One Word Monday" (one-word-monday)
JOKE_ONE_WORD_MONDAY = "Respawn"

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_ONE_WORD_MONDAY + "\n", encoding="utf-8")


main()
