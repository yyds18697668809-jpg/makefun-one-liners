# Entry for "The Monday Morning Commit Message" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("fix: revert Friday's 'quick' deploy that worked on my machine but not, apparently, on the machine that matters")
