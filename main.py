import os
os.makedirs("/output", exist_ok=True)
joke = "Deployed Friday 4:58pm. The bug waited for my first bite of pizza, then paged me, my manager, and 40,000 users, in that order."
open("/output/entry.txt", "w").write(joke + "\n")
