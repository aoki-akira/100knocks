import csv
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


def extract_features(text):
    return dict(Counter(text.split()))


def load_data(file_path):
    features = []
    labels = []

    with open(file_path, encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            features.append(extract_features(row["sentence"]))
            labels.append(int(row["label"]))

    return features, labels


train_features, train_labels = load_data("data/SST-2/train.tsv")
dev_features, dev_labels = load_data("data/SST-2/dev.tsv")

vectorizer = DictVectorizer()

X_train = vectorizer.fit_transform(train_features)
X_dev = vectorizer.transform(dev_features)

c_values = [0.01, 0.1, 1, 10, 100]

accuracies = []

for c in c_values:
    model = LogisticRegression(C=c, max_iter=1000)

    model.fit(X_train, train_labels)

    predicted_labels = model.predict(X_dev)

    accuracy = accuracy_score(dev_labels, predicted_labels)

    accuracies.append(accuracy)

    print(f"C={c}, 正解率={accuracy:.6f}")


Path("out").mkdir(exist_ok=True)

plt.plot(c_values, accuracies, marker="o")

plt.xscale("log")
plt.xlabel("Regularization Parameter C")
plt.ylabel("Accuracy")
plt.title("Regularization Parameter and Accuracy")

plt.grid()
plt.savefig("out/knock69.png", dpi=300, bbox_inches="tight")

plt.show()


with open("out/knock69.txt", "w", encoding="utf-8") as file:
    for c, accuracy in zip(c_values, accuracies):
        file.write(f"C={c}, 正解率={accuracy:.6f}\n")