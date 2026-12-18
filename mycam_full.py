# mycam_full.py — 닷새 동안 만든 기능을 모두 합친 카메라 앱 (참고용 완성본)
#   0 원본 · 1 흑백 · 2 이진화 · 3 색으로 골라내기 · 4 블러 · 5 윤곽선 · 6 나만의 필터
#   7 문서 스캐너(네 점 클릭) · 8 위험 구역 경고
#   마우스로 끌기: 고른 영역 확대 (7번 모드에서는 클릭 = 귀퉁이 찍기) · c 지우기
#   s 사진 저장 · r 녹화 · q 끝내기
import os
import time
from pathlib import Path
import cv2
import numpy as np

# ---- 카메라 소스: 이 한 줄만 바꾼다
SOURCE = 0                       # 웹캠
# SOURCE = "video/cctv.avi"      # 영상 파일
# SOURCE = "phone"               # 휴대폰 (phonecam.py)

LOWER = np.array([5, 120, 120])  # 3번: 고를 색 (HSV, 주황)
UPPER = np.array([22, 255, 255])
MY_KERNEL = np.array([[-2, -1, 0],
                      [-1,  1, 1],
                      [ 0,  1, 2]])       # 6번: 나만의 필터 (엠보싱)
ZONE = np.array([[60, 10], [280, 10], [280, 300], [60, 300]], np.int32)   # 8번: 위험 구역
W, H = 400, 300                  # 7번: 스캔 결과의 크기

mode = "0"
writer = None                    # 녹화 중이 아니면 None
start = cur = box = None         # 끌기: 누른 점, 지금 점, 고른 영역 (x, y, w, h)
pts = []                         # 스캐너: 찍은 네 점
detector = None                  # 손 찾기 모델. 8번을 처음 누를 때 불러온다


def on_mouse(event, x, y, flags, param):
    global start, cur, box
    x, y = max(x, 0), max(y, 0)
    if mode == "7":                                  # 스캐너: 귀퉁이 찍기
        if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
            pts.append([x, y])
        return
    if event == cv2.EVENT_LBUTTONDOWN:               # 누른다
        start, cur, box = (x, y), (x, y), None
    elif event == cv2.EVENT_MOUSEMOVE and start:     # 끈다
        cur = (x, y)
    elif event == cv2.EVENT_LBUTTONUP and start:     # 뗀다
        w, h = abs(x - start[0]), abs(y - start[1])
        if w > 10 and h > 10:
            box = (min(start[0], x), min(start[1], y), w, h)
        start = None


def draw_zoom(view, frame, box):
    """고른 영역을 확대해서 오른쪽 위에 붙인다. (화요일)"""
    x, y, w, h = box
    roi = frame[y:y + h, x:x + w]
    h, w = roi.shape[:2]
    if h == 0 or w == 0:
        return
    k = min(300 / w, 220 / h)
    zoom = cv2.resize(roi, None, fx=k, fy=k)
    zh, zw = zoom.shape[:2]
    x2 = view.shape[1] - 10
    view[10:10 + zh, x2 - zw:x2] = zoom
    cv2.rectangle(view, (x2 - zw, 10), (x2, 10 + zh), (0, 255, 255), 2)
    cv2.rectangle(view, (x, y), (x + w, y + h), (0, 255, 255), 2)


def scanner(frame):
    """7: 찍은 네 점 안쪽을 펴서 scan 창에 보여 준다. (금요일)"""
    view = frame.copy()
    for p in pts:
        cv2.circle(view, p, 7, (0, 255, 255), -1)
    if len(pts) == 4:
        cv2.polylines(view, [np.int32(pts)], True, (0, 255, 255), 2)
        dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
        M = cv2.getPerspectiveTransform(np.float32(pts), dst)
        cv2.imshow("scan", cv2.warpPerspective(frame, M, (W, H)))
    return view


def load_detector():
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions, vision
    buf = Path("models/hand_landmarker.task").read_bytes()
    options = vision.HandLandmarkerOptions(
        base_options=BaseOptions(model_asset_buffer=buf), num_hands=2)
    return mp, vision.HandLandmarker.create_from_options(options)


def danger(frame):
    """8: 손이 위험 구역 안에 들어오면 빨갛게 알린다. (금요일)"""
    global detector
    if detector is None:
        detector = load_detector()
    mp, det = detector
    view = frame.copy()
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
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
    cv2.polylines(view, [ZONE], True, (0, 0, 255) if inside else (0, 255, 0), 3)
    return view


def apply_mode(frame, mode):
    """지금 모드에 맞게 처리한 화면을 돌려준다. 결과는 언제나 3채널(BGR)."""
    if mode == "1":                       # 흑백 (수요일)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    if mode == "2":                       # 이진화 (수요일)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        t, binary = cv2.threshold(gray, 0, 255,
                                  cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return cv2.cvtColor(binary, cv2.COLOR_GRAY2BGR)
    if mode == "3":                       # 색으로 골라내기 (수요일)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, LOWER, UPPER)
        return cv2.bitwise_and(frame, frame, mask=mask)
    if mode == "4":                       # 블러 (목요일)
        return cv2.GaussianBlur(frame, (15, 15), 0)
    if mode == "5":                       # 윤곽선 (목요일)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 50, 150)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    if mode == "6":                       # 나만의 필터 (목요일)
        return cv2.filter2D(frame, -1, MY_KERNEL)
    if mode == "7":
        return scanner(frame)
    if mode == "8":
        return danger(frame)
    return frame.copy()                   # 0: 원본


if SOURCE == 0:
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
elif SOURCE == "phone":
    import sys; sys.path.append(".")
    from phonecam import PhoneCam
    cap = PhoneCam()                      # 폰이 접속할 때까지 기다린다
else:
    cap = cv2.VideoCapture(SOURCE)
os.makedirs("out", exist_ok=True)
cv2.namedWindow("mycam")
cv2.setMouseCallback("mycam", on_mouse)

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)

    view = apply_mode(frame, mode)
    if writer is not None:                # 처리한 화면을 녹화한다
        writer.write(view)

    show = view.copy()                    # 안내 표시는 복사본에만
    if start:                             # 끄는 중: 빨간 사각형
        cv2.rectangle(show, start, cur, (0, 0, 255), 2)
    if box:                               # 고른 영역 확대
        draw_zoom(show, view, box)
    cv2.putText(show, "mode " + mode, (10, show.shape[0] - 12),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    if writer is not None:
        cv2.circle(show, (30, 30), 12, (0, 0, 255), -1)
    cv2.imshow("mycam", show)

    key = cv2.waitKey(1)
    if key == ord("q"):
        break
    elif ord("0") <= key <= ord("8"):     # 누른 숫자가 곧 모드
        mode = chr(key)
        pts.clear()
    elif key == ord("c"):                 # 고른 영역 · 찍은 점 지우기
        box = None
        pts.clear()
    elif key == ord("s"):                 # 지금 화면을 사진으로
        name = time.strftime("out/photo_%H%M%S.png")
        cv2.imwrite(name, view)
        print("저장:", name)
    elif key == ord("r"):                 # 녹화 시작 / 정지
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
