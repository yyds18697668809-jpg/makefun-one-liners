"""A commit message is supposed to be boring, and this one confesses instead.
"Worked on my machine" is the oldest excuse in software, and here it gets quietly overruled by reality.
The joke is that the only machine that matters is the one you cannot control.
"""

import pathlib

# Entry for "The Monday Morning Commit Message" (commit-message)
JOKE_COMMIT_MESSAGE = "fix: revert Friday's 'quick' deploy that worked on my machine but not, apparently, on the machine that matters"

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_COMMIT_MESSAGE + "\n", encoding="utf-8")


main()
