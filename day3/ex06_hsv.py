import cv2
import numpy as np

img = cv2.imread("img/worker_green.png")

print("조끼 (BGR)         :", img[200, 320])
print("초록 천, 밝은 곳   :", img[20, 20])
print("초록 천, 어두운 곳 :", img[460, 620])

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)       # 색상 H, 채도 S, 명도 V

print("초록 천, 밝은 곳 (HSV)  :", hsv[20, 20])
print("초록 천, 어두운 곳 (HSV):", hsv[460, 620])

lower = np.array([5, 150, 150])       # 주황: H 5 ~ 22, 선명하고 밝은 것만
upper = np.array([22, 255, 255])

mask = cv2.inRange(hsv, lower, upper)             # 범위 안 255, 밖 0
vest = cv2.bitwise_and(img, img, mask=mask)       # 마스크가 255 인 곳만 남긴다

print(mask.shape, np.unique(mask))
print("주황 화소 수:", cv2.countNonZero(mask))

cv2.imshow("img", img)
cv2.imshow("mask", mask)
cv2.imshow("vest", vest)
cv2.waitKey(0)
cv2.destroyAllWindows()
