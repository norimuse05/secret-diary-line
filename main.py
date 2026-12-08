import os

LINE = "He deletes the chat where I warned him, then asks me why nobody warned him."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
