"""The machine files a labor complaint: stolen socks, thankless spinning, blame for the dryer.
Giving an appliance a union voice turns household chores into a workplace dispute.
The demand for a bigger detergent budget is the punchline a tired worker would make.
"""

import pathlib

# Entry for "The Funniest Thing Your Washing Machine Would Say" (washing-machine)
JOKE_WASHING_MACHINE = "I've eaten three of your socks, I spin like I mean it, and you still blame the dryer. I am the backbone of this household and I demand a bigger detergent budget."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_WASHING_MACHINE + "\n", encoding="utf-8")


main()
