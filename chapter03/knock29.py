import json
import re
import requests
import sys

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
        info[key.strip()] = value.strip()

    flag = info["国旗画像"]

    url = "https://ja.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "format": "json",
        "prop": "imageinfo",
        "iiprop": "url",
        "titles": "File:" + flag
    }

    headers = {
    "User-Agent": "NLP100Knock/1.0 (student project)"
    }
    response = requests.get(url, params=params, headers=headers)
    result = response.json()

    pages = result["query"]["pages"]

    for page in pages.values():
        image_url = page["imageinfo"][0]["url"]
        print(image_url)