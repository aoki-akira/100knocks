import os
from pathlib import Path
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("環境変数 GEMINI_API_KEY が設定されていません。")

client = genai.Client(api_key=api_key)

theme = "大学"

prompt = f"""
「{theme}」をお題として、川柳の案を10個作成してください。

条件：
・五・七・五の17音を基本とすること。
・{theme}に関係する内容にすること。
・それぞれ異なる内容にすること。
・1から10まで番号を付けて出力すること。
・川柳以外の説明は不要です。
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

answer = response.text.strip()

print("お題:", theme)
print()
print(answer)

output_dir = Path("out")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "knock46.txt"
output_file.write_text(answer, encoding="utf-8")

print(f"\n結果を {output_file} に保存しました。")