import cv2
import numpy as np

gray = cv2.imread("img/building.jpg", cv2.IMREAD_GRAYSCALE)

dx = cv2.Sobel(gray, cv2.CV_32F, 1, 0)   # 가로(x) 방향으로 미분
dy = cv2.Sobel(gray, cv2.CV_32F, 0, 1)   # 세로(y) 방향으로 미분
mag = cv2.magnitude(dx, dy)   # 크기 = √(dx² + dy²)

print(dx.min(), dx.max(), mag.max().round(1))

cv2.imshow("dx", cv2.convertScaleAbs(dx))
cv2.imshow("dy", cv2.convertScaleAbs(dy))
cv2.imshow("mag", cv2.convertScaleAbs(mag))
cv2.waitKey(0)
cv2.destroyAllWindows()
