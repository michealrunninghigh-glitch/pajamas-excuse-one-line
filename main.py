import os  # writes the entry line
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write("I didn't oversleep — my alarm snoozed me, so legally it's still 7 a.m. and pajamas are correct attire.")
