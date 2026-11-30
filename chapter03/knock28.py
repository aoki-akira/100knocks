import json
import re
import sys
import html

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter03/jawiki-country.json", "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        if data["title"] == "イギリス":
            text = data["text"]
            break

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

        value = re.sub(
            r"<ref[^>]*>.*?</ref>", "", value, flags=re.DOTALL
        )
        value = re.sub(r"<ref[^/]*/>", "", value)

        value = re.sub(r"<br\s*/?>", " ", value)

        value = re.sub(r"<[^>]+>", "", value)

        value = re.sub(r"\[https?://[^\s\]]+\s+([^\]]+)\]", r"\1", value)

        value = re.sub(r"\[https?://[^\]]+\]", "", value)

        value = html.unescape(value)

        value = value.strip()

        info[key.strip()] = value

    for key, value in info.items():
        print(key, ":", value)