"""Friday's deploy was labelled quick, which is how you know it wasn't.
The punchline is the gap between one laptop and the whole internet.
When production notices, it means everything broke at once, politely.
"""

import pathlib

JOKE_COMMIT_MESSAGE = """fix: revert Friday's "quick" deploy. It worked on my machine. Production is not my machine, and production has noticed."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_COMMIT_MESSAGE, encoding="utf-8")
