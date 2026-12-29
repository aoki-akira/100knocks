from collections import Counter
from pathlib import Path
import joblib


def extract_features(text):
    tokens = text.split()
    features = Counter(tokens)
    return dict(features)


model = joblib.load("out/knock62_model.joblib")
vectorizer = joblib.load("out/knock62_vectorizer.joblib")


text = "the worst movie I've ever seen"


features = extract_features(text)
X = vectorizer.transform([features])


predicted_label = model.predict(X)[0]


if predicted_label == 1:
    sentiment = "ポジティブ"
else:
    sentiment = "ネガティブ"


print(f"文章: {text}")
print(f"予測ラベル: {predicted_label}")
print(f"予測結果: {sentiment}")


output_path = Path("out/knock65.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    file.write(f"文章: {text}\n")
    file.write(f"予測ラベル: {predicted_label}\n")
    file.write(f"予測結果: {sentiment}\n")