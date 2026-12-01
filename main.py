"""A dating bio that turns every flaw into a feature, literally.
Suck, spin, bump — the worst pitch ever written, and the most honest one.
Coming back is the real selling point, and the cleaning is the bonus.
"""

import pathlib

JOKE_VACUUM_BIO = """I suck, I spin, I bump into things, and I always come back. Swipe right if you want a man who actually cleans up after himself."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_VACUUM_BIO, encoding="utf-8")
