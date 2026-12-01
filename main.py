import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("My code doesn't have bugs — it just develops undocumented features at 3 a.m. without telling me.")
