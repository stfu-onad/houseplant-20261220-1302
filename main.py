import os

# Revised: tighter and more resigned — March pot still bagged, replacement
# already home, so the plant accepts finishing in the small pot. 121 chars.
LINE = (
    "You bought me a bigger pot in March. It's still in the bag next to "
    "my replacement, so I'll finish dying in the small one."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
