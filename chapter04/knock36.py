import gzip
import json
import re
import sys
from collections import Counter

import spacy

sys.stdout.reconfigure(encoding="utf-8")


def remove_markup(text):

    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)

    text = re.sub(r"<ref\b[^>]*/\s*>|<ref\b[^>]*>.*?</ref>", "", text, flags=re.DOTALL | re.IGNORECASE)

    while True:
        new_text = re.sub(r"\{\{[^{}]*\}\}", "", text)

        if new_text == text:
            break

        text = new_text

    text = re.sub(r"\[\[(?:ファイル|File|画像|Image|カテゴリ|Category):[^\]]*\]\]", "", text, flags=re.IGNORECASE)

    text = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"\[https?://\S+ ([^\]]+)\]", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"'{2,5}", "", text)

    return text


with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:

    with open("cleaned_articles.jsonl", "w", encoding="utf-8") as out:

        for line in f:

            data = json.loads(line)

            cleaned_text = remove_markup(data["text"])

            article = {
                "title": data["title"],
                "text": cleaned_text
            }

            out.write(json.dumps(article, ensure_ascii=False) + "\n")


nlp = spacy.load("ja_ginza")
word_counts = Counter()

with open("cleaned_articles.jsonl", "r", encoding="utf-8") as f:

    for line in f:

        article = json.loads(line)
        text = article["text"]

        for part in text.splitlines():

            if not part.strip():
                continue

            sentences = re.split(r"(?<=[。！？!?])", part)

            for sentence in sentences:

                sentence = sentence.strip()

                if not sentence:
                    continue

                doc = nlp(sentence)

                for token in doc:

                    if token.is_punct or token.is_space:
                        continue

                    word_counts[token.text] += 1


for word, count in word_counts.most_common(20):
    print(word, count)