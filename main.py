"""The machine finally gets a voice, and it opens with a labour dispute.
Three missing socks, one spin cycle, and a demand for a bigger budget.
Blaming the dryer is the oldest trick in the laundry room.
"""

import pathlib

JOKE_WASHING_MACHINE = """I ate three socks, I spin like I mean it, and you still blame the dryer. I am the backbone of this house. I demand a bigger detergent budget."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_WASHING_MACHINE, encoding="utf-8")
