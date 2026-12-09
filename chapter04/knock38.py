
import json
import math
import sys
from collections import Counter

import spacy

sys.stdout.reconfigure(encoding="utf-8")

nlp = spacy.load("ja_ginza")

article_counts = []
texts = []
owners = []

with open("cleaned_articles.jsonl", "r", encoding="utf-8") as f:

    for line in f:

        article = json.loads(line)

        article_counts.append(Counter())

        article_index = len(article_counts) - 1

        for part in article["text"].splitlines():

            if not part.strip():
                continue

            for i in range(0, len(part), 10000):

                texts.append(part[i:i + 10000])
                owners.append(article_index)


for doc, article_index in zip(
    nlp.pipe(texts, batch_size=100),
    owners
):

    for token in doc:

        if token.pos_ == "NOUN":
            article_counts[article_index][token.text] += 1


N = len(article_counts)

document_frequency = Counter()

for counts in article_counts:

    for word in counts:
        document_frequency[word] += 1


with open("cleaned_articles.jsonl", "r", encoding="utf-8") as f:

    for i, line in enumerate(f):

        article = json.loads(line)

        if article["title"] == "日本":
            japan_index = i
            break

japan_counts = article_counts[japan_index]

total_nouns = sum(japan_counts.values())

results = []

for word, count in japan_counts.items():

    tf = count / total_nouns

    idf = math.log(N / document_frequency[word])

    tfidf = tf * idf

    results.append((word, tf, idf, tfidf))

results.sort(key=lambda x: x[3], reverse=True)

for word, tf, idf, tfidf in results[:20]:

    print(
        f"{word}\t"
        f"TF: {tf:.6f}\t"
        f"IDF: {idf:.6f}\t"
        f"TF-IDF: {tfidf:.6f}"
    )
