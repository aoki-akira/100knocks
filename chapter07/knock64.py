import csv
from collections import Counter
from pathlib import Path
import joblib


def extract_features(text):
    tokens = text.split()
    features = Counter(tokens)
    return dict(features)


with open("data/SST-2/dev.tsv", encoding="utf-8") as file:
    first_data = next(csv.DictReader(file, delimiter="\t"))

text = first_data["sentence"]
true_label = int(first_data["label"])


model = joblib.load("out/knock62_model.joblib")
vectorizer = joblib.load("out/knock62_vectorizer.joblib")


features = extract_features(text)
X = vectorizer.transform([features])

probabilities = model.predict_proba(X)[0]

negative_prob = probabilities[0]
positive_prob = probabilities[1]


print(f"文章: {text}")
print(f"正解ラベル: {true_label}")
print(f"ネガティブである確率: {negative_prob:.6f}")
print(f"ポジティブである確率: {positive_prob:.6f}")


output_path = Path("out/knock64.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    file.write(f"文章: {text}\n")
    file.write(f"正解ラベル: {true_label}\n")
    file.write(f"ネガティブである確率: {negative_prob:.6f}\n")
    file.write(f"ポジティブである確率: {positive_prob:.6f}\n")