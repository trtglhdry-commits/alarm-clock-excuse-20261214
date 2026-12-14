import os

LINE = (
    "I rang at 6:00, 6:09 and 6:18 — after three rejected calls, I "
    "assumed you had blocked my number and respected your boundaries."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
