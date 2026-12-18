# 주차장 알림 서버 (Flask) · 1일차 prac7b_alert_server.py 와 같다
#   parking_gate.py 가 보낸 글을 받아 내 디스코드 채널에 올린다.
#   1) 디스코드에서 채널 편집 → 연동 → 웹후크 → 새 웹후크 → 「웹후크 URL 복사」
#   2) 아래 WEBHOOK 에 붙여 넣는다 (이 주소는 남에게 보이지 않게 한다)
#   3) 이 파일을 먼저 실행해 켜 두고, 다른 터미널에서 parking_gate.py 를 실행한다
import os
import requests
from flask import Flask, request

WEBHOOK = os.environ.get("https://discord.com/api/webhooks/1582660690324226148/UFZXmtb4vdtim6RlMcXvwkyBL3BLum81rJA8BEgDCj-6KNnhbG29-KlcyMRrmUj4-wdP", "여기에 웹후크 URL 을 붙여 넣는다")

app = Flask(__name__)

@app.post("/alert")
def alert():
    text = request.json["text"]
    if not WEBHOOK.startswith("http"):
        print("받음(디스코드 미설정):", text)
        return {"ok": False, "why": "WEBHOOK 에 웹후크 URL 을 아직 넣지 않았다"}
    r = requests.post(WEBHOOK, json={"content": text}, timeout=10)
    print("알림:", text, "→ 디스코드 응답", r.status_code)
    return {"ok": r.ok}

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
