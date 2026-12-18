# 실시간 얼굴 모자이크 + 세로선 기준 사람 수 세기 (L->R / R->L)
# 설치: pip install ultralytics mediapipe opencv-python
from pathlib import Path
from urllib.request import urlretrieve
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
from ultralytics import YOLO

SOURCE = 0        # 웹캠 (외장 캠이면 1, 2 ... 로 바꿔 본다)
BLOCK = 12        # 모자이크 칸 수 (작을수록 굵다)
MIRROR = True     # True: 거울처럼 좌우 반전

PURPLE = (102, 0, 153)               # 라벨 바탕색 (B, G, R)
FONT = cv2.FONT_HERSHEY_DUPLEX

MODEL = Path("blaze_face_short_range.tflite")
URL = ("https://storage.googleapis.com/mediapipe-models/face_detector/"
       "blaze_face_short_range/float16/latest/blaze_face_short_range.tflite")

if not MODEL.exists():                 # 모델이 없으면 처음 한 번만 받는다
    urlretrieve(URL, MODEL)

face_detector = vision.FaceDetector.create_from_options(
    vision.FaceDetectorOptions(
        base_options=BaseOptions(model_asset_buffer=MODEL.read_bytes())))
yolo = YOLO("yolov8n.pt")              # 사람을 추적해서 선을 넘는지 센다

cap = cv2.VideoCapture(SOURCE)
if not cap.isOpened():
    raise SystemExit("카메라를 열 수 없습니다. SOURCE 번호를 바꿔 보거나, 다른 프로그램이 카메라를 쓰고 있는지 확인하세요.")

last_side = {}                       # 사람 id → 마지막으로 있던 쪽 (True = 선의 오른쪽)
lr_ids, rl_ids = set(), set()       # 왼쪽 → 오른쪽으로 간 사람 · 오른쪽 → 왼쪽으로 간 사람의 id


def draw_label(frame, text, right=False):
    """위쪽 모서리에 보라색 바탕 + 흰 글씨 라벨을 그린다 (right=True 면 오른쪽 모서리)"""
    w = frame.shape[1]
    (tw, th), _ = cv2.getTextSize(text, FONT, 1, 1)
    box_w = tw + 20
    x1 = w - box_w if right else 0
    cv2.rectangle(frame, (x1, 0), (x1 + box_w, 40), PURPLE, -1)
    cv2.putText(frame, text, (x1 + 10, 30), FONT, 1, (255, 255, 255), 1, cv2.LINE_AA)


while True:
    ok, frame = cap.read()
    if not ok:
        break
    if MIRROR:
        frame = cv2.flip(frame, 1)

    h, w = frame.shape[:2]
    line_x = w // 2                  # 화면 한가운데 세로선

    # 1) 사람 추적 + 선을 넘었는지 확인 (모자이크 하기 전의 원본 화면으로)
    result = yolo.track(frame, persist=True, classes=[0], conf=0.5, verbose=False)[0]
    crossed = False
    centers = []
    if result.boxes.id is not None:              # 추적된 사람이 없으면 id 가 None 이다
        for box, tid in zip(result.boxes.xyxy, result.boxes.id):
            x1, y1, x2, y2 = map(int, box)
            tid = int(tid)
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            centers.append((cx, cy))

            side = cx > line_x                                   # True = 선의 오른쪽
            if tid in last_side and side != last_side[tid]:      # 쪽이 바뀌었다 = 선을 넘었다
                (lr_ids if side else rl_ids).add(tid)           # 왼 → 오른쪽은 L->R, 오른 → 왼쪽은 R->L
                crossed = True
            last_side[tid] = side

    # 2) 얼굴을 찾아서 모자이크
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    faces = face_detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    for d in faces.detections:
        b = d.bounding_box
        fx1, fy1 = max(0, b.origin_x), max(0, b.origin_y)
        fx2, fy2 = min(w, b.origin_x + b.width), min(h, b.origin_y + b.height)
        if fx2 <= fx1 or fy2 <= fy1:
            continue
        small = cv2.resize(frame[fy1:fy2, fx1:fx2], (BLOCK, BLOCK))          # 줄였다가
        frame[fy1:fy2, fx1:fx2] = cv2.resize(small, (fx2 - fx1, fy2 - fy1),  # 다시 키운다
                                             interpolation=cv2.INTER_NEAREST)

    # 3) 모자이크 위에 선 · 중심점 · 숫자를 그린다 (그래야 같이 뭉개지지 않는다)
    for c in centers:
        cv2.circle(frame, c, 4, (0, 255, 255), -1)
    color = (255, 255, 255) if crossed else (255, 0, 255)        # 넘는 순간 선이 희게 깜빡인다
    cv2.line(frame, (line_x, 0), (line_x, h), color, 3)
    draw_label(frame, f"L->R: {len(lr_ids)}")
    draw_label(frame, f"R->L: {len(rl_ids)}", right=True)

    cv2.imshow("mosaic", frame)
    key = cv2.waitKey(1)
    if key == ord("q") or key == 27:                             # q 또는 Esc 로 끝내기
        break

cap.release()
cv2.destroyAllWindows()