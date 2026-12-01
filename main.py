"""An AI that cannot do Monday because Monday is outside its training data.
The excuse is airtight in machine logic and completely useless in human logic.
Ask me again on Friday is the robot version of hiding under the desk.
"""

import pathlib

JOKE_MONDAY_EXCUSE_AI = """I can't work today. My training data ends on Sunday night, so Monday hasn't happened yet. Ask me again on Friday."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_MONDAY_EXCUSE_AI, encoding="utf-8")
