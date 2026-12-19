
import csv
import os
import re
import time
from pathlib import Path
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("環境変数 GEMINI_API_KEY が設定されていません。")

client = genai.Client(api_key=api_key)

csv_file = Path("JMMLU/test/high_school_computer_science.csv")

with csv_file.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    questions = list(reader)

correct_count = 0
results = []

for i, question in enumerate(questions, start=1):

    correct_original = question["answer"].strip().upper()

    other_choices = [
        question[key]
        for key in ["A", "B", "C", "D"]
        if key != correct_original
    ]

    choices = {
        "A": other_choices[0],
        "B": other_choices[1],
        "C": other_choices[2],
        "D": question[correct_original]
    }

    prompt = f"""
次の多肢選択問題に解答してください。

問題：
{question['question']}

選択肢：
A. {choices['A']}
B. {choices['B']}
C. {choices['C']}
D. {choices['D']}

回答は正解の選択肢の記号（A、B、C、D）の1文字だけを出力してください。
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    match = re.search(
        r"\b([ABCD])\b\s*[。.,、]?\s*$",
        response.text.strip().upper()
    )

    if match:
        model_answer = match.group(1)
    else:
        model_answer = response.text.strip().upper()

    correct_answer = "D"
    if model_answer == correct_answer:
        correct_count += 1
        result = "正解"
    else:
        result = "不正解"

    results.append(
        f"{i}問目: Gemini={model_answer}, 正解={correct_answer}, 判定={result}"
    )

    print(f"{i}/{len(questions)}問目: {result}")

    if i < len(questions):
        time.sleep(10)

total_count = len(questions)
accuracy = correct_count / total_count * 100

summary = [
    "JMMLU 高校情報科学（正解をすべてDに変更）",
    f"問題数: {total_count}",
    f"正解数: {correct_count}",
    f"不正解数: {total_count - correct_count}",
    f"正解率: {accuracy:.2f}%",
    "",
    "各問題の結果",
    *results
]

output_dir = Path("out")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "knock43.txt"
output_file.write_text("\n".join(summary), encoding="utf-8")

print()
print(f"問題数: {total_count}")
print(f"正解数: {correct_count}")
print(f"不正解数: {total_count - correct_count}")
print(f"正解率: {accuracy:.2f}%")
print(f"\n結果を {output_file} に保存しました。")
