import cv2
import numpy as np

gray = cv2.imread("img/board.jpg", cv2.IMREAD_GRAYSCALE)

rng = np.random.default_rng(0)
noise = rng.normal(0, 25, gray.shape)   # 평균 0, 표준편차 25
noisy = np.clip(gray + noise, 0, 255).astype(np.uint8)

e_bad = cv2.Canny(noisy, 50, 150)   # 블러 없이
e_good = cv2.Canny(cv2.GaussianBlur(noisy, (7, 7), 0), 50, 150)

print("블러 없이 :", (e_bad > 0).sum(), "점")
print("블러 먼저 :", (e_good > 0).sum(), "점")

dark = (gray * 0.2).astype(np.uint8)   # 조명이 어두운 현장
blur = cv2.GaussianBlur(dark, (5, 5), 0)

e_dark = cv2.Canny(blur, 50, 150)
e_fix1 = cv2.Canny(blur, 10, 30)   # 임곗값을 낮춘다
eq = cv2.equalizeHist(dark)   # 어제: 히스토그램 평활화
e_fix2 = cv2.Canny(cv2.GaussianBlur(eq, (5, 5), 0), 50, 150)

print("그대로        :", (e_dark > 0).sum(), "점")
print("임곗값 낮춤   :", (e_fix1 > 0).sum(), "점")
print("평활화한 뒤   :", (e_fix2 > 0).sum(), "점")

cv2.imshow("dark", dark)
cv2.imshow("e_dark", e_dark)
cv2.imshow("e_fix2", e_fix2)
cv2.waitKey(0)
cv2.destroyAllWindows()
