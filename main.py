import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Pickles in a milkshake: the brine cuts the sweet, the cold crunches against the cream — it's a dare that tastes like it was right all along.")
