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

for text_line in text.splitlines():
    match = re.match(r"^(={2,})\s*(.*?)\s*\1$", text_line)

    if match:
        level = len(match.group(1)) - 1
        section_name = match.group(2)

        print(level, section_name)