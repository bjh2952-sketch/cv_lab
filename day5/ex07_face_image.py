from pathlib import Path
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

buf = Path("models/blaze_face_short_range.tflite").read_bytes()
options = vision.FaceDetectorOptions(
    base_options=BaseOptions(model_asset_buffer=buf))
detector = vision.FaceDetector.create_from_options(options)

img = cv2.imread("img/hand.jpg")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))

print("얼굴의 수:", len(result.detections))
for d in result.detections:
    b = d.bounding_box               # 왼쪽 위 (x, y) 와 가로 · 세로
    print(b.origin_x, b.origin_y, b.width, b.height)
    print("점수:", round(d.categories[0].score, 2))
    cv2.rectangle(img, (b.origin_x, b.origin_y),
                  (b.origin_x + b.width, b.origin_y + b.height), (0, 255, 0), 3)

cv2.imshow("face", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
