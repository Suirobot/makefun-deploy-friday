import os

LINE = (
    "Deployed Friday 4:58pm. The bug politely waited for my first sip of beer, "
    "then paged me, my manager, and 40,000 users, in that order."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
