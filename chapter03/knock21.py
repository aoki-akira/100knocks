import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter03/jawiki-country.json", "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        if data["title"] == "イギリス":
            for text_line in data["text"].splitlines():

                if text_line.startswith("[[Category:"):
                    print(text_line)

            break