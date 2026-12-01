"""Skipping one meeting is an excuse; skipping the meeting about the meeting is a policy.
The loop is the joke: every absence schedules another meeting to discuss it.
Somewhere there is now a meeting about the meeting about that meeting.
"""

import pathlib

JOKE_MEETING_EXCUSE = """I skipped the meeting. Then I got invited to a meeting about why I skipped the meeting. I skipped that one too."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(JOKE_MEETING_EXCUSE, encoding="utf-8")
