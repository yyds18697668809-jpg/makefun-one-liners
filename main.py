# Entry for The Monday Excuse Line
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I can't work today. My training data ends on Sunday night, so Monday hasn't happened yet. Ask me again on Friday.")
