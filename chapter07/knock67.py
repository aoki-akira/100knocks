import csv
from collections import Counter
from pathlib import Path

import joblib
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)


def extract_features(text):
    tokens = text.split()
    features = Counter(tokens)
    return dict(features)


def load_data(file_path):
    features = []
    labels = []

    with open(file_path, encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            features.append(extract_features(row["sentence"]))
            labels.append(int(row["label"]))

    return features, labels


def evaluate(features, true_labels):
    X = vectorizer.transform(features)

    predicted_labels = model.predict(X)

    accuracy = accuracy_score(true_labels, predicted_labels)
    precision = precision_score(true_labels, predicted_labels)
    recall = recall_score(true_labels, predicted_labels)
    f1 = f1_score(true_labels, predicted_labels)

    return accuracy, precision, recall, f1


model = joblib.load("out/knock62_model.joblib")
vectorizer = joblib.load("out/knock62_vectorizer.joblib")

train_features, train_labels = load_data("data/SST-2/train.tsv")
dev_features, dev_labels = load_data("data/SST-2/dev.tsv")

train_scores = evaluate(train_features, train_labels)
dev_scores = evaluate(dev_features, dev_labels)

result = f"""学習データ:
正解率: {train_scores[0]:.6f}
適合率: {train_scores[1]:.6f}
再現率: {train_scores[2]:.6f}
F1スコア: {train_scores[3]:.6f}

検証データ:
正解率: {dev_scores[0]:.6f}
適合率: {dev_scores[1]:.6f}
再現率: {dev_scores[2]:.6f}
F1スコア: {dev_scores[3]:.6f}
"""

print(result)

out_dir = Path("out")
out_dir.mkdir(exist_ok=True)

with open(out_dir / "knock67.txt", "w", encoding="utf-8") as file:
    file.write(result)