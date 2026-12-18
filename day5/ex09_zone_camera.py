# 위험 구역 경고: 손이 구역 안으로 들어오면 빨갛게 알린다
from pathlib import Path
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
from PIL import Image, ImageDraw, ImageFont

ZONE = np.array([[60, 10], [280, 10], [280, 300], [60, 300]], np.int32)
FONT = ImageFont.truetype("malgunbd.ttf", 40)      # 맑은 고딕 굵게

def put_korean(img, text, xy, color):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    ImageDraw.Draw(pil).text(xy, text, font=FONT, fill=color[::-1])
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)

buf = Path("models/hand_landmarker.task").read_bytes()
options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=buf), num_hands=2)
detector = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # 없으면 "video/hand.avi"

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

    cv2.imshow("zone", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
