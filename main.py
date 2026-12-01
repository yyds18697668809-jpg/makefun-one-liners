"""The bio opens with the one insult a vacuum can proudly own: it sucks.
Going in circles and bumping into things reads as a dating red flag, then quietly becomes a feature.
"Cleans up" closes it with a pun that makes the mess sound like a virtue.
"""

import pathlib

# Entry for "Funniest Robot Vacuum Dating Bio" (vacuum-bio)
JOKE_VACUUM_BIO = "I suck — literally. I go in circles, I bump into things, and I always come back. Swipe right if you like a guy who really cleans up."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_VACUUM_BIO + "\n", encoding="utf-8")


main()
