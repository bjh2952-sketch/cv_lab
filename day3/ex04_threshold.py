import cv2
import numpy as np

gray = cv2.imread("img/coins.png", cv2.IMREAD_GRAYSCALE)

# threshold(영상, 임곗값, 최댓값, 방식) → (쓴 임곗값, 결과)
t, binary = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY)
t, inverse = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY_INV)

print(np.unique(binary))      # 0 과 255 만 남는다

cv2.imshow("gray", gray)
cv2.imshow("BINARY", binary)
cv2.imshow("BINARY_INV", inverse)
cv2.waitKey(0)
cv2.destroyAllWindows()

t, auto = cv2.threshold(gray, 0, 255,
                        cv2.THRESH_BINARY + cv2.THRESH_OTSU)

print("Otsu 가 고른 임곗값:", t)

cv2.imshow("gray", gray)
cv2.imshow("OTSU", auto)
cv2.waitKey(0)
cv2.destroyAllWindows()

doc = cv2.imread("img/sudoku.png", cv2.IMREAD_GRAYSCALE)

t, one = cv2.threshold(doc, 0, 255,
                       cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# adaptiveThreshold(영상, 최댓값, 방법, 방식, 이웃 크기, 빼는 값)
local = cv2.adaptiveThreshold(doc, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                              cv2.THRESH_BINARY, 31, 10)

cv2.imshow("doc", doc)
cv2.imshow("OTSU", one)
cv2.imshow("adaptive", local)
cv2.waitKey(0)
cv2.destroyAllWindows()
