import os
line = "Your session expired; the 47 minutes of unsaved work you were about to commit just became a login screen."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
