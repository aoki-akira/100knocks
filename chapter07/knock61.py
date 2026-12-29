import csv
from collections import Counter
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "SST-2"
OUT_DIR = BASE_DIR / "out"

OUT_DIR.mkdir(parents=True, exist_ok=True)


def extract_features(text):
    tokens = text.split()
    features = Counter(tokens)

    return dict(features)


def load_data(file_path):
    data = []

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            text = row["sentence"]
            label = row["label"]

            item = {
                "text": text,
                "label": label,
                "feature": extract_features(text)
            }

            data.append(item)

    return data


train_data = load_data(DATA_DIR / "train.tsv")
dev_data = load_data(DATA_DIR / "dev.tsv")


print("学習データの最初の事例")
print(train_data[0])

print()
print(f"学習データ数: {len(train_data)}")
print(f"検証データ数: {len(dev_data)}")


with open(OUT_DIR / "knock61.txt", "w", encoding="utf-8") as file:
    file.write("学習データの最初の事例\n")
    file.write(str(train_data[0]))
    file.write("\n\n")
    file.write(f"学習データ数: {len(train_data)}\n")
    file.write(f"検証データ数: {len(dev_data)}\n")