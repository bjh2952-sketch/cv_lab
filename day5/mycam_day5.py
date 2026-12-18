# mycam.py — 나만의 카메라 앱 (5일차: 7 문서 스캐너, 8 위험 구역 경고, 0 원본)
import os
import time
from pathlib import Path
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

# ---- 카메라 소스: 이 한 줄만 바꾼다
SOURCE = 0                       # 웹캠
# SOURCE = "video/hand.avi"      # 영상 파일
# SOURCE = "phone"               # 휴대폰 (phonecam.py)

ZONE = np.array([[60, 10], [280, 10], [280, 300], [60, 300]], np.int32)
W, H = 400, 300                  # 스캔 결과의 크기
pts = []                         # 스캐너: 내가 찍은 네 점

buf = Path("models/hand_landmarker.task").read_bytes()
options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=buf), num_hands=2)
detector = vision.HandLandmarker.create_from_options(options)


def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
        pts.append([x, y])


def scanner(frame):
    """7: 찍은 네 점 안쪽을 펴서 scan 창에 보여 준다."""
    view = frame.copy()
    for p in pts:
        cv2.circle(view, p, 7, (0, 255, 255), -1)
    if len(pts) == 4:
        cv2.polylines(view, [np.int32(pts)], True, (0, 255, 255), 2)
        dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
        M = cv2.getPerspectiveTransform(np.float32(pts), dst)
        cv2.imshow("scan", cv2.warpPerspective(frame, M, (W, H)))
    return view


def danger(frame):
    """8: 손이 위험 구역 안에 들어오면 빨갛게 알린다."""
    view = frame.copy()
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    inside = False
    for hand in result.hand_landmarks:
        for p in hand:
            x, y = int(p.x * w), int(p.y * h)
            cv2.circle(view, (x, y), 4, (0, 255, 0), -1)
            if cv2.pointPolygonTest(ZONE, (x, y), False) >= 0:
                inside = True
    if inside:
        red = view.copy()
        cv2.fillPoly(red, [ZONE], (0, 0, 255))
        view = cv2.addWeighted(red, 0.4, view, 0.6, 0)
        cv2.putText(view, "DANGER", (330, 440),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5)
    color = (0, 0, 255) if inside else (0, 255, 0)
    cv2.polylines(view, [ZONE], True, color, 3)
    return view


def apply_mode(frame, mode):
    """지금 모드에 맞게 처리한 화면을 돌려준다. 새 기능은 여기에 한 줄씩 붙인다."""
    if mode == "7":
        return scanner(frame)
    if mode == "8":
        return danger(frame)
    return frame.copy()          # 0: 원본


if SOURCE == 0:
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
elif SOURCE == "phone":
    import sys; sys.path.append(".")
    from phonecam import PhoneCam
    cap = PhoneCam()             # 폰이 접속할 때까지 기다린다
else:
    cap = cv2.VideoCapture(SOURCE)
os.makedirs("out", exist_ok=True)
cv2.namedWindow("mycam")
cv2.setMouseCallback("mycam", on_mouse)

mode = "0"
writer = None                    # 녹화 중이 아니면 None

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)

    view = apply_mode(frame, mode)
    if writer is not None:       # 처리한 화면을 녹화한다
        writer.write(view)

    show = view.copy()           # 안내 표시는 복사본에만
    cv2.rectangle(show, (500, 8), (632, 44), (0, 0, 0), -1)
    cv2.putText(show, "mode " + mode, (510, 34),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    if writer is not None:
        cv2.circle(show, (30, 30), 12, (0, 0, 255), -1)
    cv2.imshow("mycam", show)

    key = cv2.waitKey(1)
    if key == ord("q"):
        break
    elif key in (ord("0"), ord("7"), ord("8")):
        mode = chr(key)          # 누른 숫자가 곧 모드
        pts.clear()
    elif key == ord("s"):        # 지금 화면을 사진으로
        name = time.strftime("out/photo_%H%M%S.png")
        cv2.imwrite(name, view)
        print("저장:", name)
    elif key == ord("r"):        # 녹화 시작 / 정지
        if writer is None:
            h, w = view.shape[:2]
            name = time.strftime("out/video_%H%M%S.mp4")
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(name, fourcc, 30, (w, h))
            print("녹화 시작:", name)
        else:
            writer.release()
            writer = None
            print("녹화 끝")

if writer is not None:
    writer.release()
cap.release()
cv2.destroyAllWindows()
