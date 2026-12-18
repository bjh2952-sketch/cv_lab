# 미니 프로젝트 · 주차장 출차 관리
#   출차 카메라 영상에서 번호판을 OCR 모델(EasyOCR)로 읽는다.
#   등록 차량이면 바를 연다. 방문 차량이면 입차 기록으로 요금을 매기고, 정산 뒤 바를 연다.
#   일어난 일은 알림 서버(alert_server.py)를 거쳐 디스코드로 보낸다.
#
#   준비: pip install easyocr requests pillow flask
#     - easyocr 를 깔면 opencv-python-headless 가 따라 깔려 cv2.imshow 가 안 될 수 있다. 그러면
#       pip uninstall -y opencv-python-headless
#       pip install --force-reinstall opencv-contrib-python
#     - 처음 실행할 때 한글 번호판을 읽는 모델 파일을 내려받는다 (1~2분)
#   실행: cv_lab 폴더에서  ① python parking/alert_server.py   ② python parking/parking_gate.py
#   내 카메라로: SOURCE = 0  (휴대폰 화면에 번호판 사진을 띄워 비춰 본다)
import csv
import os
import re
import time
from collections import Counter

import cv2
import numpy as np
import requests
import easyocr
from PIL import Image, ImageDraw, ImageFont

SOURCE = r"C:\cv_lab\parking\exit_gate.mp4"
SERVER = "http://127.0.0.1:5000/alert"
EVERY = 10        # 10 프레임마다 한 번 번호판을 읽는다 (모델이 느리다)
NEED = 3          # 번호가 3번 읽히면 차가 바 앞에 섰다고 보고 판정한다
GONE = 6          # 6번 연속 번호가 안 보이면 차가 떠난 것
CONF = 0.5        # 모델이 50% 넘게 확신하는 글자만 쓴다
OPEN_SEC = 3      # 바가 열려 있는 시간(초)
FONT_PATH = "C:/Windows/Fonts/malgun.ttf"
PLATE = re.compile(r"[0-9], {2-3}, [가-힣], [0-9], {4}")      # TODO 1: 12가3456, 123가4567 모양 (숫자 2~3개 + 한글 1개 + 숫자 4개)


def put_korean(img, text, org, size=28, color=(255, 255, 255)):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil)
    font = ImageFont.truetype(FONT_PATH, size)
    b, g, r = color
    draw.text(org, text, font=font, fill=(r, g, b))
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)


# ── 1. 등록 차량 · 입차 기록 읽기 ─────────────────────────
registered = {}                                   # 번호 → 이름
with open(r"C:\cv_lab\parking\registered.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        registered[row["번호"]] = row["이름"]

entered = {}                                      # 번호 → 입차 시각 "09:10"
with open(r"C:\cv_lab\parking\entry_log.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        entered[row["번호"]] = row["입차"]

print("등록 차량", len(registered), "대 · 입차 기록", len(entered), "대")


# ── 2. 번호판 읽기 (OCR 모델) ─────────────────────────────
reader = easyocr.Reader(["ko"], gpu=False)        # 한글 + 숫자를 읽는 모델


def read_plate(frame):
    results = reader.readtext(frame)              # [(위치, 글자, 확신도), ...]
    text = "".join(r[1] for r in results if r[2] > CONF)
    text = re.sub(r"[^0-9가-힣]", "", text)       # 숫자 · 한글만 남긴다
    m = PLATE.search(text)                        # 그중에서 번호판 모양만 뽑는다
    return m.group() if m else None


def pick(votes):                                  # 여러 번 읽은 결과 중 하나를 고른다
    known = [p for p in votes if p in registered or p in entered]
    if known:                                     # 명부에 있는 번호가 읽혔으면 그것으로
        return Counter(known).most_common(1)[0][0]
    return Counter(votes).most_common(1)[0][0]    # 없으면 가장 많이 읽힌 번호


# ── 3. 요금 · 알림 ────────────────────────────────────────
def parking_minutes(entry):                       # "09:10" → 지금까지 몇 분
    h, m = map(int, entry.split(":"))
    now = time.localtime()
    return (now.tm_hour * 60 + now.tm_min - (h * 60 + m)) % 1440


def fee(minutes):                                 # 30분 무료, 10분당 1,000원, 하루 최대 20,000원
    if minutes <= 30:
        return 0
    return min((minutes - 30 + 9) // 10 * 1000, 20000)                                # TODO 2: 30분 넘은 시간을 10분 단위로 올림해 1,000원씩, 최대 20,000원


def send(text):
    print("알림:", text)
    try:
        requests.post(SERVER, json={"text": text}, timeout=5)
    except requests.RequestException:
        print("  (알림 서버가 꺼져 있다)")


def judge(plate, frame):                          # 번호 하나를 판정하고 바를 열지 정한다
    now = time.strftime("%H:%M:%S")
    shot = "out/gate_" + time.strftime("%H%M%S") + ".jpg"
    cv2.imwrite(shot, frame)                      # 바 앞에서 찍은 사진

    if plate in registered:                                    # TODO 3: 등록 차량인가?
        kind, pay, opened = "등록", 0, True
        msg = f"🚗 {now} 출차 {plate} · 등록 차량({registered[plate]}) → 바 열림"
    elif plate in entered:                                  # TODO 4: 입차 기록이 있는 방문 차량인가?
        minutes = parking_minutes(entered[plate])
        kind, pay, opened = "방문", fee(minutes), True
        msg = (f"🅿️ {now} 출차 {plate} · 방문 차량 · 입차 {entered[plate]} · "
               f"{minutes}분 주차 · 요금 {pay:,}원 → 정산 후 바 열림")
    else:
        kind, pay, opened = "확인", 0, False
        msg = f"⚠️ {now} {plate} · 입차 기록 없음 → 관리자 확인"

    send(msg)
    if not os.path.exists("out/gate_log.csv"):     # 처음 만들 때만 제목 줄 + 엑셀용 BOM
        with open("out/gate_log.csv", "w", encoding="utf-8-sig") as f:
            f.write("시각,번호,구분,요금,사진\n")
    with open("out/gate_log.csv", "a", encoding="utf-8") as f:
        f.write(f"{now},{plate},{kind},{pay},{shot}\n")
    return kind, pay, opened


# ── 4. 화면에 차단기 그리기 ───────────────────────────────
def draw_bar(img, opened):
    h, w = img.shape[:2]
    px, py = w - 40, h - 30                       # 기둥 위치
    cv2.rectangle(img, (px - 12, py - 90), (px + 12, py), (40, 40, 40), -1)
    if opened:                                    # 바가 위로 선다
        cv2.line(img, (px, py - 90), (px, 10), (0, 0, 255), 10)
        for y in range(20, py - 90, 40):
            cv2.line(img, (px, y), (px, y + 20), (255, 255, 255), 10)
    else:                                         # 바가 가로로 막는다
        cv2.line(img, (20, py - 80), (px, py - 80), (0, 0, 255), 10)
        for x in range(30, px, 40):
            cv2.line(img, (x, py - 80), (x + 20, py - 80), (255, 255, 255), 10)
    return img


# ── 5. 메인 루프 ──────────────────────────────────────────
cap = cv2.VideoCapture(SOURCE)
votes = []                                        # 이번 차에서 읽힌 번호들
misses = 0                                        # 번호가 연속으로 안 읽힌 횟수
judged = False                                    # 이번 차를 이미 판정했나
cars = 0
open_until = 0
status, color = "차량 대기 중", (255, 255, 255)
n = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break
    n += 1

    if n % EVERY == 0:
        plate = read_plate(frame)
        if plate:
            votes.append(plate)
            misses = 0
        else:
            misses += 1
            if misses >= GONE:                    # 차가 떠났다 → 다음 차를 기다린다
                votes, judged = [], False
                if time.time() > open_until:
                    status, color = "차량 대기 중", (255, 255, 255)

        if votes and not judged:
            status, color = f"인식 중 {pick(votes)} ({len(votes)}/{NEED})", (0, 255, 255)
            if len(votes) >= NEED:
                best = pick(votes)
                judged = True
                cars += 1
                kind, pay, opened = judge(best, frame)
                if kind == "등록":
                    status, color = f"{best}  등록 차량 · 안녕히 가세요", (0, 255, 0)
                elif kind == "방문":
                    status, color = f"{best}  방문 차량 · 요금 {pay:,}원", (0, 200, 255)
                else:
                    status, color = f"{best}  입차 기록 없음 · 관리자 호출", (0, 0, 255)
                if opened:
                    open_until = time.time() + OPEN_SEC

    view = frame.copy()
    cv2.rectangle(view, (0, 0), (view.shape[1], 44), (0, 0, 0), -1)
    view = put_korean(view, status, (10, 6), 26, color)
    view = draw_bar(view, time.time() < open_until)
    cv2.imshow("parking gate", view)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
print("처리한 차량", cars, "대 · 기록은 out/gate_log.csv")
