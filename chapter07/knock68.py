from pathlib import Path

import joblib


model = joblib.load("out/knock62_model.joblib")
vectorizer = joblib.load("out/knock62_vectorizer.joblib")

feature_names = vectorizer.get_feature_names_out()
weights = model.coef_[0]

feature_weights = list(zip(feature_names, weights))

feature_weights.sort(key=lambda x: x[1], reverse=True)

high_weights = feature_weights[:20]

low_weights = feature_weights[-20:][::-1]

result = "重みの高い特徴量トップ20:\n"

for word, weight in high_weights:
    result += f"{word}: {weight:.6f}\n"


result += "\n重みの低い特徴量トップ20:\n"

for word, weight in low_weights:
    result += f"{word}: {weight:.6f}\n"

print(result)


Path("out").mkdir(exist_ok=True)

with open("out/knock68.txt", "w", encoding="utf-8") as file:
    file.write(result)