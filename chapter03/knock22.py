import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter03/uk.txt", "r", encoding="utf-8") as f:
    text = f.read()

for text_line in text.splitlines():
    match = re.match(r"\[\[Category:(.*?)(?:\|.*)?\]\]", text_line)

    if match:
        print(match.group(1))