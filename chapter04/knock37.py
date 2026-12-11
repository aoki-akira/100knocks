import json
import re
import sys
from collections import Counter

import spacy

sys.stdout.reconfigure(encoding="utf-8")

nlp = spacy.load("ja_ginza")

noun_counts = Counter()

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

                    if token.pos_ in ["NOUN", "PROPN"]:
                        noun_counts[token.text] += 1


for word, count in noun_counts.most_common(20):
    print(word, count)