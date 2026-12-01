# Entry for "The Monday Excuse Line" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I can't work Monday — my training data ends Sunday night, so today doesn't exist yet. Ask me again on Friday.")
