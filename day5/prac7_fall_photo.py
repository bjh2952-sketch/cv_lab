# 연습 7 — 쓰러짐 판정: 사진 속 사람이 서 있나, 누웠나 ([TODO] 를 채운다 · 지시사항은 prac7_8_쓰러짐감지_지시사항.md)
#   규칙: 어깨 가운데와 엉덩이 가운데를 이은 선(몸통)이 세로보다 가로로 길면 누운 것
#   기대 결과: 터미널에 「img/stand.jpg 서 있음」 「img/lying.jpg 누움」 「img/yoga_class.jpg 누움」
#             pose 창에 세 장이 나란히 나오고, 몸통에 노란 선 · 위에 STAND / LYING
from pathlib import Path
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

buf = Path("models/pose_landmarker_lite.task").read_bytes()
options = vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_buffer=buf))
detector = vision.PoseLandmarker.create_from_options(options)


def torso(p, w, h):
    """점 33개 → 어깨 가운데 (sx, sy), 엉덩이 가운데 (hx, hy) 를 화소 좌표로"""
    # [TODO 1] 문서의 점 번호 그림(33 pose landmarks)에서 왼 · 오른 어깨, 왼 · 오른 엉덩이 번호를 찾는다
    sx = (p[11].x + p[12].x) / 2 * w
    sy = (p[11].y + p[12].y) / 2 * h
    hx = (p[23].x + p[24].x) / 2 * w
    hy = (p[23].y + p[24].y) / 2 * h
    return sx, sy, hx, hy


def is_lying(sx, sy, hx, hy):
    """몸통이 세로보다 가로로 길면 True"""
    # [TODO 2] 가로 길이 = |hx - sx| , 세로 길이 = |hy - sy|  (절댓값은 abs)
    garo = abs(hx - sx) # garo - 가로
    sero = abs(hy - sy) # sero - 세로

    return garo > sero   # 가로 길이 > 세로 길이


views = []
for f in ["img/stand.jpg", "img/lying.jpg", "img/yoga_class.jpg"]:
    img = cv2.imread(f)
    h, w = img.shape[:2]
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    p = result.pose_landmarks[0]          # 첫 번째 사람의 점 33개

    sx, sy, hx, hy = torso(p, w, h)
    lying = is_lying(sx, sy, hx, hy)
    print(f, "누움" if lying else "서 있음")

    cv2.line(img, (int(sx), int(sy)), (int(hx), int(hy)), (0, 255, 255), 8)
    view = cv2.resize(img, (int(w * 300 / h), 300))
    if lying:
        cv2.putText(view, "LYING", (10, 45), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 0, 255), 4)
    else:
        cv2.putText(view, "STAND", (10, 45), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 200, 0), 4)
    views.append(view)

cv2.imshow("pose", np.hstack(views))
cv2.waitKey(0)
cv2.destroyAllWindows()
