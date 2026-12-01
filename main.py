# Entry for Cat Hotel Review: One Line, No Mercy
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("One star. Dinner was late, the bed was already mine, and staff kept asking me to move. I will never stay here again. Unfortunately, I live here.")
