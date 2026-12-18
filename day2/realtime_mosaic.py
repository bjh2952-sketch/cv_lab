# 실시간 얼굴 모자이크 (MediaPipe) — 설치: pip install mediapipe opencv-python
from pathlib import Path
from urllib.request import urlretrieve
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

SOURCE = 0        # 웹캠
BLOCK = 12        # 모자이크 칸 수 (작을수록 굵다)
MODEL = Path("blaze_face_short_range.tflite")
URL = ("https://storage.googleapis.com/mediapipe-models/face_detector/"
       "blaze_face_short_range/float16/latest/blaze_face_short_range.tflite")

if not MODEL.exists():                 # 모델이 없으면 처음 한 번만 받는다
    urlretrieve(URL, MODEL)

detector = vision.FaceDetector.create_from_options(
    vision.FaceDetectorOptions(
        base_options=BaseOptions(model_asset_buffer=MODEL.read_bytes())))

cap = cv2.VideoCapture(SOURCE)
while True:
    ok, frame = cap.read()
    if not ok:
        break
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))

    for d in result.detections:
        b = d.bounding_box
        x1, y1 = max(0, b.origin_x), max(0, b.origin_y)
        x2, y2 = min(w, b.origin_x + b.width), min(h, b.origin_y + b.height)
        if x2 <= x1 or y2 <= y1:
            continue
        small = cv2.resize(frame[y1:y2, x1:x2], (BLOCK, BLOCK))        # 줄였다가
        frame[y1:y2, x1:x2] = cv2.resize(small, (x2 - x1, y2 - y1),    # 다시 키운다
                                         interpolation=cv2.INTER_NEAREST)

    cv2.imshow("mosaic", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()