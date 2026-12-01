# Entry for "The Funniest Deadline Excuse" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I didn't miss the deadline — I was on time, but the deadline was in a different timezone and nobody told me which one.")
