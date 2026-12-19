
import os
from pathlib import Path
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("環境変数 GEMINI_API_KEY が設定されていません。")

client = genai.Client(api_key=api_key)

prompt = """
つばめちゃんは渋谷駅から東急東横線に乗り、自由が丘駅で乗り換えました。
東急大井町線の大井町方面の電車に乗り換えたとき、
各駅停車に乗車すべきところ、間違えて急行に乗車してしまったことに気付きました。
自由が丘の次の急行停車駅で降車し、反対方向の電車で一駅戻った駅が
つばめちゃんの目的地でした。
目的地の駅の名前を答えてください。
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

answer = response.text.strip()

output_dir = Path("out")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "knock44.txt"
output_file.write_text(answer, encoding="utf-8")

print("Geminiの回答:")
print(answer)
print(f"\n結果を {output_file} に保存しました。")
