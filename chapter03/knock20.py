import json
import gzip
import sys

sys.stdout.reconfigure(encoding="utf-8")

with gzip.open("chapter03/jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        if data["title"] == "イギリス":
            with open("chapter03/uk.txt", "w", encoding="utf-8") as out:
                out.write(data["text"])

            print(data["text"])
            break
