import cv2
import numpy as np

img = cv2.imread("img/board.jpg")

blur = cv2.blur(img, (9, 9))   # 9 × 9 평균 필터

cv2.imshow("img", img)
cv2.imshow("blur", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

kernel = np.ones((9, 9), np.float32) / 81   # 81칸이 모두 1/81
mine = cv2.filter2D(img, -1, kernel)

diff = np.abs(mine.astype(int) - blur) #abs = 절대값
print(kernel.sum().round(3), diff.max())

gauss = cv2.GaussianBlur(img, (9, 9), 0)   # 0 = 퍼짐 정도를 알아서

k1 = cv2.getGaussianKernel(5, 0)   # 5칸짜리 가중치
print(k1.ravel().round(3)) # 1차원으로 파는 함수

cv2.imshow("blur", blur)
cv2.imshow("gauss", gauss)
cv2.waitKey(0)
cv2.destroyAllWindows()
