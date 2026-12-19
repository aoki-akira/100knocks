import spacy
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("chapter04/text.txt", "r", encoding="utf-8") as f:
    text = f.read()

nlp = spacy.load("ja_ginza")
doc = nlp(text)

for token in doc:
    if token.text == "メロス" and token.dep_ == "nsubj":
        print(token.head.text)