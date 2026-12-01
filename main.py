"""The excuse is a perfect loop: escaping meetings by attending a meeting about meetings.
It mocks corporate fixes that cure the disease by prescribing more of it.
Everyone recognizes the calendar that solves overload with more calendar.
"""

import pathlib

# Entry for "The Funniest Excuse for Skipping a Meeting" (meeting-excuse)
JOKE_MEETING_EXCUSE = "Sorry, I can't make it — my calendar just invited me to a meeting about cutting down on meetings."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_MEETING_EXCUSE + "\n", encoding="utf-8")


main()
