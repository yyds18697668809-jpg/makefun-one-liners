# Entry for "One-Line Language Roast" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("JavaScript: the only language where '[] + []' is an empty string, '[] + {}' is an object, and somehow both are your fault.")
