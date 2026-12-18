import cv2
import numpy as np

img = cv2.imread("img/board.jpg")

kernel = np.array([[ 0, -1,  0],
                   [-1,  5, -1],
                   [ 0, -1,  0]])
sharp = cv2.filter2D(img, -1, kernel)   # -1 = 입력과 같은 자료형

print(kernel.sum())   # 계수의 합
cv2.imshow("img", img)
cv2.imshow("sharp", sharp)
cv2.waitKey(0)
cv2.destroyAllWindows()

blur = cv2.GaussianBlur(img, (0, 0), 3)   # 흐린 사진
sharp2 = cv2.addWeighted(img, 1.5, blur, -0.5, 0)
# 원본 × 1.5 − 흐린 사진 × 0.5 = 원본 + (원본 − 흐림) × 0.5

cv2.imshow("sharp2", sharp2)
cv2.waitKey(0)
cv2.destroyAllWindows()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

kernel = np.array([[-2, -1, 0],
                   [-1,  0, 1],
                   [ 0,  1, 2]])
emboss = cv2.filter2D(gray, -1, kernel, delta=128)   # 결과에 128 을 더한다

print(kernel.sum())
cv2.imshow("emboss", emboss)
cv2.waitKey(0)
cv2.destroyAllWindows()
