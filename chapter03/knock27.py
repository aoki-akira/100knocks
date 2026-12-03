import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter03/uk.txt", "r", encoding="utf-8") as f:
    text = f.read()

match = re.search(r"\{\{基礎情報 国(.*?)\n\}\}", text, re.DOTALL)

if match:
    template = match.group(1)

    pattern = r"\|(.+?)\s*=\s*(.*?)(?=\n\||\Z)"
    fields = re.findall(pattern, template, re.DOTALL)

    info = {}

    for key, value in fields:
        value = value.strip()

        value = re.sub(r"'{2,5}", "", value)

        value = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", value)

        info[key.strip()] = value

    for key, value in info.items():
        print(key, ":", value)