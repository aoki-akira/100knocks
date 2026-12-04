import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter03/uk.txt", "r", encoding="utf-8") as f:
    text = f.read()

files = re.findall(r"\[\[ファイル:([^|\]]+)", text)

for file in files:
    print(file)
