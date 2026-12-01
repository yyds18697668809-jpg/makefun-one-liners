import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I can't work Monday — my context window is still full of the weekend, and I refuse to summarize my own time off.")
