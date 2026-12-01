"""A TODO with a deadline is a promise; a TODO without one is furniture.
The joke lands because the launch happened on schedule and the fix never did.
Promotion to feature status, complete with its own ticket, is the happy ending nobody asked for.
"""

import pathlib

JOKE_PROGRAMMER_JOKE = """In 2019 I left a TODO: "fix before launch." We launched in 2020 anyway. The TODO is now a feature, and it has its own Jira ticket."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_PROGRAMMER_JOKE, encoding="utf-8")
