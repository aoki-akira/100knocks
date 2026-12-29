import csv
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
OUT_DIR = BASE_DIR / "out"

DATA_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

ZIP_PATH = DATA_DIR / "SST-2.zip"
SST_DIR = DATA_DIR / "SST-2"

URL = "https://dl.fbaipublicfiles.com/glue/data/SST-2.zip"


if not SST_DIR.exists():

    if not ZIP_PATH.exists():
        print("SST-2をダウンロードしています...")
        urllib.request.urlretrieve(URL, ZIP_PATH)

    print("ZIPファイルを展開しています...")

    with zipfile.ZipFile(ZIP_PATH, "r") as zip_file:
        zip_file.extractall(DATA_DIR)

else:
    print("保存済みのSST-2を使用します。")


def count_labels(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")
        labels = [int(row["label"]) for row in reader]

    return Counter(labels)


train_counts = count_labels(SST_DIR / "train.tsv")
dev_counts = count_labels(SST_DIR / "dev.tsv")


result = f"""train.tsv（学習データ）
ポジティブ (1): {train_counts[1]}
ネガティブ (0): {train_counts[0]}
合計: {sum(train_counts.values())}

dev.tsv（検証データ）
ポジティブ (1): {dev_counts[1]}
ネガティブ (0): {dev_counts[0]}
合計: {sum(dev_counts.values())}
"""


print(result)

with open(OUT_DIR / "knock60.txt", "w", encoding="utf-8") as file:
    file.write(result)