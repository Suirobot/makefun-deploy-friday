from pathlib import Path
joke = "I deployed on Friday so confidently that my weekend plans now have an incident channel, a rollback playlist, and a dinner reservation with the office vending machine."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(joke + "\n")
