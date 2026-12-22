import os
line = "I'm at 3% and in Low Power Mode, so you'll have to experience my death in 720p."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
