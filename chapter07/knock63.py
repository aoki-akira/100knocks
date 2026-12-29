import csv
from collections import Counter
from pathlib import Path

import joblib


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "SST-2"
OUT_DIR = BASE_DIR / "out"
OUT_DIR.mkdir(parents=True, exist_ok=True)

model = joblib.load(OUT_DIR / "knock62_model.joblib")
vectorizer = joblib.load(OUT_DIR / "knock62_vectorizer.joblib")

with open(DATA_DIR / "dev.tsv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter="\t")
    first_data = next(reader)

text = first_data["sentence"]
true_label = int(first_data["label"])

features = dict(Counter(text.split()))

X = vectorizer.transform([features])

predicted_label = model.predict(X)[0]

is_correct = predicted_label == true_label

result = (
    f"文章: {text}\n"
    f"予測ラベル: {predicted_label}\n"
    f"正解ラベル: {true_label}\n"
    f"一致しているか: {is_correct}\n"
)

print(result)

with open(OUT_DIR / "knock63.txt", "w", encoding="utf-8") as file:
    file.write(result)