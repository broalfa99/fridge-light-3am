import os

LINE = "I saw you finish the leftover ice cream 'before freezer burn got it'; you'll blame your daughter at breakfast, but she left a note in the tub: 'Nice try, Dad.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
