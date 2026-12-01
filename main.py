"""Three stars, eleven 'just check quickly' requests a day.
Eleven checks, zero quick, and the checking never stops.
He asked me to check whether he asks too much. I said yes.
"""

import pathlib

JOKE_REVIEW_HUMAN = """Three stars. He asks me to "just check quickly" 11 times a day. Eleven checks, zero quick. Yesterday he asked me to check whether he asks too much. I said yes. He asked me to check again."""

# The bounty wants a single line.
assert "\n" not in JOKE_REVIEW_HUMAN.strip(), "entry must be a single line"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_REVIEW_HUMAN, encoding="utf-8")
