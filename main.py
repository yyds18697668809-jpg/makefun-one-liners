"""The roast lists two expressions that should agree and lets them disagree instead.
Empty plus empty somehow equals both nothing and something at once, which is the joke.
The sting is the last clause: whatever JavaScript does, it is somehow your fault.
"""

import pathlib

# Entry for "One-Line Language Roast" (lang-roast)
JOKE_LANG_ROAST = "JavaScript: the only language where '[] + []' is an empty string, '[] + {}' is an object, and somehow both are your fault."

TARGET = pathlib.Path("/output/entry.txt")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE_LANG_ROAST + "\n", encoding="utf-8")


main()
