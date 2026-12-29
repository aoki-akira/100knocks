import csv
from collections import Counter
from pathlib import Path

import joblib
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "SST-2"
OUT_DIR = BASE_DIR / "out"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def extract_features(text):
    tokens = text.split()
    return dict(Counter(tokens))


def load_data(file_path):
    data = []

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            item = {
                "text": row["sentence"],
                "label": int(row["label"]),
                "feature": extract_features(row["sentence"])
            }
            data.append(item)

    return data


train_data = load_data(DATA_DIR / "train.tsv")

features = [item["feature"] for item in train_data]
labels = [item["label"] for item in train_data]

vectorizer = DictVectorizer()
X_train = vectorizer.fit_transform(features)
y_train = labels

model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

joblib.dump(model, OUT_DIR / "knock62_model.joblib")
joblib.dump(vectorizer, OUT_DIR / "knock62_vectorizer.joblib")

result = (
    f"学習データ数: {len(train_data)}\n"
    f"特徴量の数: {X_train.shape[1]}\n"
    "ロジスティック回帰モデルの学習が完了しました。\n"
)

print(result)

with open(OUT_DIR / "knock62.txt", "w", encoding="utf-8") as file:
    file.write(result)