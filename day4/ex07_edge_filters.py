import cv2
import numpy as np

gray = cv2.imread("img/building.jpg", cv2.IMREAD_GRAYSCALE)

kx = np.array([[ 0, 0, 0],
               [-1, 1, 0],
               [ 0, 0, 0]])   # 가로 방향 차분
ky = np.array([[0, -1, 0],
               [0,  1, 0],
               [0,  0, 0]])   # 세로 방향 차분

dx = cv2.filter2D(gray, cv2.CV_32F, kx)   # 결과를 실수로 받는다
dy = cv2.filter2D(gray, cv2.CV_32F, ky)
print(dx.dtype, dx.min(), dx.max())

cv2.imshow("gray", gray)
cv2.imshow("dx", cv2.convertScaleAbs(dx))   # 절댓값 → uint8
cv2.imshow("dy", cv2.convertScaleAbs(dy))
cv2.waitKey(0)
cv2.destroyAllWindows()

a = cv2.filter2D(gray, -1, kx)   # uint8: 음수는 0 이 된다
b = cv2.convertScaleAbs(dx)   # 실수로 계산한 뒤 절댓값

print("uint8 로 계산 :", (a > 30).sum(), "점")
print("실수로 계산   :", (b > 30).sum(), "점")

r1 = np.array([[-1, 0, 0],
               [ 0, 1, 0],
               [ 0, 0, 0]])   # ↖ 방향 차이
r2 = np.array([[0, 0, -1],
               [0, 1,  0],
               [0, 0,  0]])   # ↗ 방향 차이

g1 = cv2.filter2D(gray, cv2.CV_32F, r1)
g2 = cv2.filter2D(gray, cv2.CV_32F, r2)
rob = cv2.convertScaleAbs(np.abs(g1) + np.abs(g2))

cv2.imshow("roberts", rob)
cv2.waitKey(0)
cv2.destroyAllWindows()
