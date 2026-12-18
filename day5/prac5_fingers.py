# 연습 5 — 수신호 읽기 (카메라 버전): 웹캠 · 폰캠 앞에서 손 모양을 바꾸면 명령이 바로 바뀐다
#   규칙과 명령은 사진 버전(prac5_fingers.py)과 같다.
#   명령: 엄지척 → 승인 · 편 손가락 1 개 → 저속 · 2 개 → 고속 · 그 밖 → 정지
#   같은 명령이 HOLD 장 동안 이어져야 "확정" 한다 (손을 바꾸는 도중의 어중간한 모양을 무시)
#   q : 끝
from pathlib import Path
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
from PIL import Image, ImageDraw, ImageFont

USE_PHONE = False                    # 웹캠이 없으면 True (cv_lab 폴더의 phonecam.py 를 쓴다)
HOLD = 10                            # 몇 장 연속 같아야 확정할지
TIPS = [8, 12, 16, 20]               # 검지 · 중지 · 약지 · 새끼손가락의 끝
FONT = ImageFont.truetype("malgunbd.ttf", 44)
COLORS = {"승인": (0, 200, 0), "저속": (0, 200, 255), "고속": (0, 0, 255), "정지": (255, 255, 255)}


def put_korean(img, text, xy, color):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    ImageDraw.Draw(pil).text(xy, text, font=FONT, fill=color[::-1])
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)


buf = Path("models/hand_landmarker.task").read_bytes()
options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=buf), num_hands=1)
detector = vision.HandLandmarker.create_from_options(options)


def read_signal(hand):
    """점 21개 → (편 손가락 수, 명령)"""
    count = 0
    for tip in TIPS:
        if hand[tip].y < hand[tip - 2].y:
            count += 1
    thumb = count == 0 and hand[4].y < hand[5].y
    if thumb:
        cmd = "승인"
    elif count == 1:
        cmd = "저속"
    elif count == 2:
        cmd = "고속"
    else:
        cmd = "정지"
    return count, cmd


if USE_PHONE:
    import sys; sys.path.append(".")
    from phonecam import PhoneCam
    cap = PhoneCam()
else:
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

last, same, fixed = None, 0, "-"     # 직전 명령, 연속 횟수, 확정된 명령

while True:
    ok, frame = cap.read()
    if not ok:
        break
    if not USE_PHONE:
        frame = cv2.flip(frame, 1)   # 거울처럼 (좌우만 바뀌어 위·아래 규칙에는 영향 없음)
    h, w = frame.shape[:2]

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))

    if result.hand_landmarks:                    # 손이 보일 때만
        hand = result.hand_landmarks[0]
        count, cmd = read_signal(hand)
        for p in hand:
            cv2.circle(frame, (int(p.x * w), int(p.y * h)), 4, (0, 255, 0), -1)

        same = same + 1 if cmd == last else 1
        last = cmd
        if same >= HOLD:
            fixed = cmd
        frame = put_korean(frame, f"{cmd} ({count})", (16, 10), (200, 200, 200))
    else:
        last, same = None, 0
        frame = put_korean(frame, "손 없음", (16, 10), (150, 150, 150))

    frame = put_korean(frame, "명령: " + fixed, (16, h - 64), COLORS.get(fixed, (255, 255, 255)))
    cv2.imshow("signal", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()