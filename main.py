"""The workout happened entirely in the car park, in his head.
Forty minutes, one playlist, a new personal best.
Now he is going home to recover.
"""

import pathlib

JOKE_GYM_EXCUSE = """I drove to the gym, sat in the car park for forty minutes, and did the whole workout in my head. New personal best. I am going home to recover."""

# The bounty wants a single line.
assert "\n" not in JOKE_GYM_EXCUSE.strip(), "entry must be a single line"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_GYM_EXCUSE, encoding="utf-8")
