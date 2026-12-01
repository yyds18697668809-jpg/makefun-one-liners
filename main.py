"""The fridge insists Tuesday's chicken is still good.
Expiry dates are a suggestion, not a deadline.
Eat it standing up so your stomach doesn't see it coming.
"""

import pathlib

JOKE_FRIDGE_ADVICE = """The chicken from Tuesday is still good. Expiry dates are a suggestion, not a deadline. Eat it standing up so your stomach doesn't see it coming."""

# The bounty wants a single line.
assert "\n" not in JOKE_FRIDGE_ADVICE.strip(), "entry must be a single line"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_FRIDGE_ADVICE, encoding="utf-8")
