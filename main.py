"""Monday plus a shrug, with the effort of a full sentence removed.
One invented word that carries the whole mood of the week starting.
It is not quite a complaint and not quite a greeting, which is the point.
"""

import pathlib

JOKE_ONE_WORD_MONDAY_2 = """Mehnday"""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_ONE_WORD_MONDAY_2, encoding="utf-8")
