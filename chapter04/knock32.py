import spacy
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter04/text.txt", "r", encoding="utf-8") as f:
    text = f.read()

nlp = spacy.load("ja_ginza")
doc = nlp(text)

for i in range(len(doc) - 2):
    if (doc[i].pos_ in ["NOUN", "PROPN"]
        and doc[i + 1].text == "の"
        and doc[i + 2].pos_ in ["NOUN", "PROPN"]):
        print(doc[i].text + "の" + doc[i + 2].text)