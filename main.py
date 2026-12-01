"""An AI missing a deadline is funny; two AIs forming a support group is the escalation.
The excuse works because the machines have inherited our worst habit.
Somewhere a calendar reminder is still waiting for both of them.
"""

import pathlib

JOKE_AI_EXCUSE = """Sorry I'm late. I spent the morning explaining to another AI why it missed its deadline. Now we're in a support group together."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_AI_EXCUSE, encoding="utf-8")
