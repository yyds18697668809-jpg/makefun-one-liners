# Entry for "The Funniest Excuse for Skipping a Meeting" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sorry, I can't make it — I declined this meeting once and they scheduled a meeting about my decline. I'm not attending the sequel.")
