"""The gag flips blame into praise: bugs become features, just undocumented ones.
The 3 a.m. detail sells it, because that is the hour when a tired coder stops trusting their own eyes.
It lands because every programmer has blamed the hour instead of the code.
"""

import pathlib

# Entry for "The One-Liner Room: Funniest Programmer Joke" (programmer-joke)
JOKE_PROGRAMMER_JOKE = "My code doesn't have bugs — it just develops undocumented features at 3 a.m. without telling me."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_PROGRAMMER_JOKE + "\n", encoding="utf-8")


main()
