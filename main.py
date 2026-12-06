import os

LINE = (
    "I asked my agent yes or no; it spawned six subagents, held a meeting, "
    "and returned a confident maybe — citing the meeting."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
