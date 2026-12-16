import os

ENTRY = (
    "Formula: [Name], saw [company] [trigger] — [peer] [quantified result]\n"
    "Example: Maya, saw Acme hire 12 reps — Bolt cut ramp time 31%\n"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
