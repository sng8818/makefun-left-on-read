import os
line = 'I saw your message, drafted three replies, held a funeral for each, and chose the dignity of silence.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line.strip())
print(line.strip())
