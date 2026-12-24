import os
first = "You tied a red ribbon on my handle so you'd spot me, "
second = "then grabbed every black suitcase but me."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(first + second)
