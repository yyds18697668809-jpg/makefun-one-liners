"""The reviewer is the cat, and the hotel is its own house, which flips the whole complaint.
Every grievance is really the cat describing its ordinary life as if it were bad service.
The kicker is the cat refusing to leave a place it already owns.
"""

import pathlib

# Entry for "Cat Hotel Review: One Line, No Mercy" (cat-hotel)
JOKE_CAT_HOTEL = "One star. The food arrives late, the bed is already mine, and the staff keeps asking me to move. Would not stay again — unfortunately, I live here."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_CAT_HOTEL + "\n", encoding="utf-8")


main()
