# Entry for "One Word Monday" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Mondaze")
