import mediapipe as mp

print(mp.__version__)
print(hasattr(mp, "solutions"))    # 옛 방식(mp.solutions)이 있는가

from pathlib import Path
import cv2
from mediapipe.tasks.python import BaseOptions, vision

# 1) 모델 파일을 읽어 「손 찾는 도구」 를 만든다
buf = Path("models/hand_landmarker.task").read_bytes()
options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=buf), num_hands=2)
detector = vision.HandLandmarker.create_from_options(options)

# 2) 사진을 RGB 로 바꿔 넘긴다
img = cv2.imread("img/hand.jpg")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))

# 3) 결과: 손마다 점 21개
print("손의 수:", len(result.hand_landmarks))
hand = result.hand_landmarks[0]
print("점의 수:", len(hand))
tip = hand[8]                      # 8번 = 검지 끝
print("검지 끝:", round(tip.x, 3), round(tip.y, 3))   # 0 ~ 1 사이의 비율

h, w = img.shape[:2]
view = img.copy()
pts = [(int(p.x * w), int(p.y * h)) for p in hand]   # 비율 → 화소 좌표
print("검지 끝:", pts[8])

for c in vision.HandLandmarksConnections.HAND_CONNECTIONS:
    cv2.line(view, pts[c.start], pts[c.end], (255, 255, 255), 2)
for p in pts:
    cv2.circle(view, p, 5, (0, 0, 255), -1)
cv2.circle(view, pts[8], 12, (0, 255, 255), 3)       # 검지 끝

cv2.imshow("hand", view)
cv2.waitKey(0)
cv2.destroyAllWindows()
