import cv2
import numpy as np

# 위험 구역: 꼭짓점을 차례로 적은 다각형
ZONE = np.array([[60, 10], [280, 10], [280, 300], [60, 300]], np.int32)

for p in [(170, 150), (400, 150), (280, 200)]:
    r = cv2.pointPolygonTest(ZONE, p, False)
    print(p, r)                      # +1 안, -1 밖, 0 경계 위
