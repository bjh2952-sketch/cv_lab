import cv2
import numpy as np

img = cv2.imread("img/board.jpg")
h, w = img.shape[:2]

k = 0.3                          # 기울이는 정도
M = np.float32([[1, k, 0],       # x 에 y 의 0.3배를 더한다
                [0, 1, 0]])
new_w = int(w + k * h)           # 밀린 만큼 가로를 넓힌다
sheared = cv2.warpAffine(img, M, (new_w, h))

print(img.shape, "→", sheared.shape)
cv2.imshow("sheared", sheared)
cv2.waitKey(0)
cv2.destroyAllWindows()
