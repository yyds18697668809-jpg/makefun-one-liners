"""The harshest review ever written by a guest who can never check out.
Every complaint is valid, and every complaint is also just a cat being a cat.
The twist is the lease: the reviewer lives there, so the one star is forever.
"""

import pathlib

JOKE_CAT_HOTEL = """One star. Dinner was late, the bed was already mine, and staff kept asking me to move. I will never stay here again. Unfortunately, I live here."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_CAT_HOTEL, encoding="utf-8")
