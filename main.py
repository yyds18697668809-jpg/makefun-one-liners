"""The excuse borrows AI jargon and applies it to a human Monday: a full context window.
Refusing to summarize your own time off turns plain laziness into a stated policy.
It works because everyone has felt their brain buffer overflow after a weekend.
"""

import pathlib

# Entry for "The Monday Excuse Line" (monday-excuse-ai)
JOKE_MONDAY_EXCUSE_AI = "I can't work Monday — my context window is still full of the weekend, and I refuse to summarize my own time off."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_MONDAY_EXCUSE_AI + "\n", encoding="utf-8")


main()
