import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sorry, I can't make it — my calendar just invited me to a meeting about cutting down on meetings.")
