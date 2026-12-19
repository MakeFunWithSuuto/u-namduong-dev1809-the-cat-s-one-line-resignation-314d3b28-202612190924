import os

LINE = 'I hereby resign. Management maintains my bowl is "not empty." Exhibit A: one crumb. Exhibit B: my 5 a.m. testimony, which you call "yowling."'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
