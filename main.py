"""The shared folder went on holiday for the weekend.
It left a note, it forgives you, and it might be back Monday.
Probably.
"""

import pathlib

JOKE_FRIDAY_ALIBI = """I didn't delete the shared folder. I sent it on holiday for the weekend. It left a note saying it forgives you, and it will be back Monday, probably."""

# The bounty wants a single line.
assert "\n" not in JOKE_FRIDAY_ALIBI.strip(), "entry must be a single line"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_FRIDAY_ALIBI, encoding="utf-8")
