import os
from pathlib import Path
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("環境変数 GEMINI_API_KEY が設定されていません。")

client = genai.Client(api_key=api_key)

chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

prompt44 = """
つばめちゃんは渋谷駅から東急東横線に乗り、自由が丘駅で乗り換えました。
東急大井町線の大井町方面の電車に乗り換えたとき、
各駅停車に乗車すべきところ、間違えて急行に乗車してしまったことに気付きました。
自由が丘の次の急行停車駅で降車し、反対方向の電車で一駅戻った駅が
つばめちゃんの目的地でした。
目的地の駅の名前を答えてください。
"""

response44 = chat.send_message(prompt44)

print("問題44の回答:")
print(response44.text)

prompt45 = """
さらに、つばめちゃんが自由が丘駅で乗り換えたとき、
先ほどとは反対方向の急行電車に間違って乗車してしまった場合を考えます。
目的地の駅に向かうため、自由が丘の次の急行停車駅で降車した後、
反対方向の各駅停車に乗車した場合、何駅先の駅で降りれば良いでしょうか？
"""

response45 = chat.send_message(prompt45)

answer = response45.text.strip()

print("\n問題45の回答:")
print(answer)

output_dir = Path("out")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "knock45.txt"
output_file.write_text(answer, encoding="utf-8")

print(f"\n結果を {output_file} に保存しました。")
