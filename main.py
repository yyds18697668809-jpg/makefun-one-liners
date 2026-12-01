"""Technically on time is the last refuge of the late.
Blaming a mystery time zone turns a missed deadline into a scheduling puzzle.
Nobody told me which one is the detail that makes it almost believable.
"""

import pathlib

JOKE_DEADLINE_EXCUSE = """I didn't miss the deadline. I was on time. The deadline was in another time zone, and nobody told me which one."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_DEADLINE_EXCUSE, encoding="utf-8")
