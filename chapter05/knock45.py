import os
from pathlib import Path
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("環境変数 GEMINI_API_KEY が設定されていません。")

client = genai.Client(api_key=api_key)

input_file = Path("out/knock44.txt")
previous_answer = input_file.read_text(encoding="utf-8")

chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

chat.send_message(
    f"先ほどの質問に対する回答は以下のとおりです。\n{previous_answer}"
)

prompt = """
さらに、つばめちゃんが自由が丘駅で乗り換えたとき、
先ほどとは反対方向の急行電車に間違って乗車してしまった場合を考えます。
目的地の駅に向かうため、自由が丘の次の急行停車駅で降車した後、
反対方向の各駅停車に乗車した場合、何駅先の駅で降りれば良いでしょうか？
"""

response = chat.send_message(prompt)

answer = response.text.strip()

print("Geminiの回答:")
print(answer)

output_file = Path("out/knock45.txt")
output_file.write_text(answer, encoding="utf-8")

print(f"\n結果を {output_file} に保存しました。")