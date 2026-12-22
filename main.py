import os
os.makedirs("/output", exist_ok=True)
line = 'AI stocks beat Bitcoin over the next 12 months — they sell shovels to every company digging for profit, while Bitcoin sells only the hope someone pays more later.'
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
