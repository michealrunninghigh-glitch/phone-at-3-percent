import os
line = "I'm dying at 3% in a house with eleven chargers — and not one of them fits me."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
