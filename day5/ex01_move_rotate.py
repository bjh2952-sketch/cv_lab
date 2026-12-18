import cv2
import numpy as np

img = cv2.imread("img/board.jpg")
h, w = img.shape[:2]

M = np.float32([[1, 0, 100],     # x 는 +100
                [0, 1, 50]])     # y 는 +50
moved = cv2.warpAffine(img, M, (w, h))   # (가로, 세로)

cv2.imshow("img", img)
cv2.imshow("moved", moved)
cv2.waitKey(0)
cv2.destroyAllWindows()

p = np.array([200, 100, 1])      # 점 (x=200, y=100) 뒤에 1
print(M @ p)                     # 행렬 곱 → 옮겨진 자리

center = (w / 2, h / 2)
M = cv2.getRotationMatrix2D(center, 30, 1.0)   # 중심, 각도, 배율
print(M.round(2))

rotated = cv2.warpAffine(img, M, (w, h))
cv2.imshow("rotated", rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()

cos, sin = abs(M[0, 0]), abs(M[0, 1])
new_w = int(h * sin + w * cos)   # 돌린 뒤의 가로
new_h = int(h * cos + w * sin)   # 돌린 뒤의 세로
M[0, 2] += new_w / 2 - w / 2     # 가운데로 옮긴다
M[1, 2] += new_h / 2 - h / 2

full = cv2.warpAffine(img, M, (new_w, new_h))
print(img.shape, "→", full.shape)
cv2.imshow("rotated", rotated)
cv2.imshow("full", full)
cv2.waitKey(0)
cv2.destroyAllWindows()

r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
print(img.shape, "→", r90.shape)
