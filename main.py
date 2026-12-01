"""The defence sounds almost reasonable right up until the body files its response.
Brine against sweetness is a real argument; the stomach's lawsuit is the verdict.
Three glasses is the detail that turns a dare into a medical event.
"""

import pathlib

JOKE_FOOD_COMBO = """Pickles in a milkshake: the brine cuts the sweetness and the cold crunch meets the cream. Three glasses in, my stomach filed for divorce and took the kidneys as witnesses."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_FOOD_COMBO, encoding="utf-8")
