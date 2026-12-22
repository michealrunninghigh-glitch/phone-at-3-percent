import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Low Power Mode is on, so you'll have to experience my death in 720p.")
