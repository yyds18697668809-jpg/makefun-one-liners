"""Monday plus a daze, which is exactly how the morning feels.
Seven letters doing the work of an entire complaint.
It sounds like a day and a state of mind at the same time.
"""

import pathlib

JOKE_ONE_WORD_MONDAY = """Mondaze"""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_ONE_WORD_MONDAY, encoding="utf-8")
