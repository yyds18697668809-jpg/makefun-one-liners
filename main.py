"""The dog's walk is twenty minutes of standing still.
Every lamppost sniffed twice, zero walking done.
This is not a walk. This is a hostage situation.
"""

import pathlib

JOKE_PETS_COMPLAIN = """He takes me for a walk, then stands still for twenty minutes scrolling his phone. I have sniffed every lamppost on this street twice. This is not a walk. This is a hostage situation."""

# The bounty wants a single line.
assert "\n" not in JOKE_PETS_COMPLAIN.strip(), "entry must be a single line"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_PETS_COMPLAIN, encoding="utf-8")
