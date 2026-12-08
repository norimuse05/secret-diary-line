import os


def diary_line():
    # One sentence: the boss deletes the warning, then complains no one warned him.
    first = "He deletes the chat where I warned him,"
    second = "then asks me why nobody warned him."
    return first + " " + second


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(diary_line() + "\n")
