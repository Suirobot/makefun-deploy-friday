import os

LINE = (
    "I deployed at 4:58 on Friday; the bug politely waited for my first "
    "sip of beer before introducing itself to 40,000 users."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
