"""Two empty things add up to two different answers, and neither makes sense.
The roast works because the language is guilty and the programmer takes the blame.
Somehow both your fault is the part every JavaScript developer already knows by heart.
"""

import pathlib

JOKE_LANG_ROAST = """In JavaScript, [] + [] is "" and [] + {} is "[object Object]". Two different answers, somehow both your fault."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_LANG_ROAST, encoding="utf-8")
