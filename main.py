"""The alarm clock that lets you snooze twice and still be late.
Nine minutes early, two snoozes, zero minutes saved.
Being better rested about being late is the whole product.
"""

import pathlib

JOKE_PITCH_TANK = """Meet the Early Riser 3000: it wakes you nine minutes early so you can hit snooze twice and still arrive exactly as late as yesterday, only better rested about it."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_PITCH_TANK, encoding="utf-8")
