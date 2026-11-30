import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter03/jawiki-country.json", "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        if data["title"] == "イギリス":
            text = data["text"]
            break

files = re.findall(r"\[\[ファイル:([^|\]]+)", text)

for file in files:
    print(file)