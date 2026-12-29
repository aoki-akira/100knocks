import csv
from collections import Counter
from pathlib import Path

import joblib
from sklearn.metrics import confusion_matrix


def extract_features(text):
    tokens = text.split()
    features = Counter(tokens)
    return dict(features)


model = joblib.load("out/knock62_model.joblib")
vectorizer = joblib.load("out/knock62_vectorizer.joblib")

texts = []
true_labels = []

with open("data/SST-2/dev.tsv", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter="\t")

    for row in reader:
        texts.append(row["sentence"])
        true_labels.append(int(row["label"]))

features = [extract_features(text) for text in texts]

X = vectorizer.transform(features)

predicted_labels = model.predict(X)

cm = confusion_matrix(true_labels, predicted_labels)

result = f"""混同行列:
{cm}

行: 正解ラベル
列: 予測ラベル
"""

print(result)

out_dir = Path("out")
out_dir.mkdir(exist_ok=True)

with open(out_dir / "knock66.txt", "w", encoding="utf-8") as file:
    file.write(result)