
import os
from pathlib import Path

from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("環境変数 GEMINI_API_KEY が設定されていません。")

client = genai.Client(api_key=api_key)

prompt = """
以下の問題に解答してください。

9世紀に活躍した人物に関係するできごとについて述べた次のア～ウを
年代の古い順に正しく並べてください。

ア　藤原時平は，策謀を用いて菅原道真を政界から追放した。
イ　嵯峨天皇は，藤原冬嗣らを蔵人頭に任命した。
ウ　藤原良房は，承和の変後，藤原氏の中での北家の優位を確立した。

解答は記号の順番を出力してください。
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

answer = response.text

output_dir = Path("out")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "knock40.txt"
output_file.write_text(answer, encoding="utf-8")

print(answer)

