# 연습 7 덤 · 디스코드 알림 서버 (Flask)
#   prac7b_visitor_alert.py 가 보낸 글을 받아 내 디스코드 채널에 올린다.
#   준비: pip install flask requests
#   1) 디스코드에서 채널 편집 → 연동 → 웹후크 → 새 웹후크 → 「웹후크 URL 복사」
#   2) 아래 WEBHOOK 에 붙여 넣는다 (이 주소를 아는 사람은 누구나 글을 올릴 수 있다. 남에게 보이지 않게 한다)
#   3) 이 파일을 실행해 켜 둔다. 그다음 다른 터미널에서 prac7b_visitor_alert.py 를 실행한다
import os
import requests
from flask import Flask, request

#WEBHOOK = os.environ.get("https://discord.com/api/webhooks/1581925872263372820/tbFaIeeCckMiT_mUeku4PQgmT-rTOHNIttHdJB-NgjO8cehElx8JADAukSWhygvW3wzL", "여기에 웹후크 URL 을 붙여 넣는다")
WEBHOOK = "https://discord.com/api/webhooks/1581925872263372820/tbFaIeeCckMiT_mUeku4PQgmT-rTOHNIttHdJB-NgjO8cehElx8JADAukSWhygvW3wzL"

app = Flask(__name__)

@app.post("/alert")
def alert():
    text = request.json["text"]                                  # 받은 글
    if not WEBHOOK.startswith("http"):
        return {"ok": False, "why": "WEBHOOK 에 웹후크 URL 을 아직 넣지 않았다"}
    r = requests.post(WEBHOOK, json={"content": text}, timeout=10)   # 디스코드로 넘긴다
    print("알림:", text, "→ 디스코드 응답", r.status_code)
    return {"ok": r.ok}

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)                         # 내 PC 안에서만 받는다
