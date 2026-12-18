# 위험 구역 경고: 손이 구역 안으로 들어오면 빨갛게 알리고, 들어온 순간의 화면을 사진으로 저장한다
import time
from pathlib import Path
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
from PIL import Image, ImageDraw, ImageFont

ZONE = np.array([[60, 10], [280, 10], [280, 300], [60, 300]], np.int32)
FONT = ImageFont.truetype("malgunbd.ttf", 40)      # 맑은 고딕 굵게
COOLDOWN = 2.0       # 사진을 저장한 뒤 이 시간(초) 안에는 다시 저장하지 않는다 (경계에서 손이 떨릴 때 여러 장 방지)


def put_korean(img, text, xy, color):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    ImageDraw.Draw(pil).text(xy, text, font=FONT, fill=color[::-1])
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)


buf = Path("models/hand_landmarker.task").read_bytes()
options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=buf), num_hands=2)
detector = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # 없으면 "video/hand.avi"

Path("out").mkdir(exist_ok=True)           # 저장할 폴더 (없으면 imwrite 가 조용히 실패한다)
was_inside = False                         # 바로 앞 프레임에서 손이 구역 안에 있었나
count = 0                                  # 저장한 장수
last_save = 0.0                            # 마지막으로 저장한 시각

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))

    inside = False
    for hand in result.hand_landmarks:             # 손마다
        for p in hand:                             # 점 21개마다
            x, y = int(p.x * w), int(p.y * h)
            cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)
            if cv2.pointPolygonTest(ZONE, (x, y), False) >= 0:
                inside = True                      # 한 점이라도 안에 있다

    if inside:
        red = frame.copy()
        cv2.fillPoly(red, [ZONE], (0, 0, 255))
        frame = cv2.addWeighted(red, 0.4, frame, 0.6, 0)   # 구역을 반투명 빨강으로
        frame = put_korean(frame, "위험 구역 진입!", (300, 400), (0, 0, 255))
    color = (0, 0, 255) if inside else (0, 255, 0)
    cv2.polylines(frame, [ZONE], True, color, 3)

    # ── 구역에 막 들어온 순간(False → True)에만 사진을 저장한다 ──
    if inside and not was_inside and time.time() - last_save > COOLDOWN:
        count += 1
        name = time.strftime("out/danger_%H%M%S") + f"_{count}.jpg"
        if cv2.imwrite(name, frame):               # 저장에 실패하면 False 를 돌려준다
            print("저장:", name)
        else:
            print("저장 실패:", name)
        last_save = time.time()
    was_inside = inside                            # 다음 프레임과 비교하려고 지금 상태를 기억한다 (if 밖!)

    cv2.imshow("zone", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
print("저장한 사진:", count, "장")