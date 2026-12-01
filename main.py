"""One word does the whole job: the weekend was a pause button, and Monday hits play.
It treats the week like a video that resumes on its own, whether you were ready or not.
The humor is in how small the word is for how heavy Monday feels.
"""

import pathlib

# Entry for "One Word for Monday" (one-word-monday-2)
JOKE_ONE_WORD_MONDAY_2 = "Unpaused"

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_ONE_WORD_MONDAY_2 + "\n", encoding="utf-8")


main()
