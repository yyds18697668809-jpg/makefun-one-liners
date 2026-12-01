# Entry for "Cat Hotel Review: One Line, No Mercy" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("One star. The food arrives late, the bed is already mine, and the staff keeps asking me to move. Would not stay again — unfortunately, I live here.")
