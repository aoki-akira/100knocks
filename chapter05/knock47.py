import os
from pathlib import Path
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("環境変数 GEMINI_API_KEY が設定されていません。")

client = genai.Client(api_key=api_key)

input_file = Path("out/knock46.txt")
senryu = input_file.read_text(encoding="utf-8")

prompt = f"""
以下の川柳10個について、それぞれの面白さを10段階で評価してください。

評価基準：
・1点：面白さがほとんどない
・10点：非常に面白い
・川柳の内容や表現を考慮して評価すること。

川柳：
{senryu}

各川柳について、番号、川柳、評価点、評価理由を表示してください。
最後に10個の平均点も表示してください。
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

answer = response.text.strip()

print("川柳の評価結果:")
print(answer)

output_dir = Path("out")
output_dir.mkdir(exist_ok=True)
output_file = output_dir / "knock47.txt"
output_file.write_text(answer, encoding="utf-8")

print(f"\n結果を {output_file} に保存しました。")