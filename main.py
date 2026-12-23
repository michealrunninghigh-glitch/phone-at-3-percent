import os
line = "My dying wish: warn my replacement that you always wait until 3% — run."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
