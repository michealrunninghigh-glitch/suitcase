import os
first = "The airline lost me for a day; you sat on my zipper "
second = "to fit the souvenirs and left me packed by the door for a week."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(first + second)
