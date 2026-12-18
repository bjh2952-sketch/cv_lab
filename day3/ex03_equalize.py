import cv2
import numpy as np

dark = cv2.imread("img/yard_dark.jpg", cv2.IMREAD_GRAYSCALE)

eq = cv2.equalizeHist(dark)       # 히스토그램 평활화(평탄화)

print("전:", dark.min(), "~", dark.max(), "평균", round(dark.mean()))
print("후:", eq.min(), "~", eq.max(), "평균", round(eq.mean()))

cv2.imshow("dark", dark)
cv2.imshow("equalizeHist", eq)
cv2.waitKey(0)
cv2.destroyAllWindows()

night = cv2.imread("img/night.jpg", cv2.IMREAD_GRAYSCALE)

eq2 = cv2.equalizeHist(night)     # 사진 전체를 한 번에

clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
local = clahe.apply(night)        # 8 × 8 구역마다 따로, 한도를 두고

cv2.imshow("night", night)
cv2.imshow("equalizeHist", eq2)
cv2.imshow("CLAHE", local)
cv2.waitKey(0)
cv2.destroyAllWindows()

color = cv2.imread("img/yard_dark.jpg")

lab = cv2.cvtColor(color, cv2.COLOR_BGR2LAB)      # L 밝기, a · b 색
l, a, b = cv2.split(lab)
l = clahe.apply(l)                                # 밝기 채널만 고친다
better = cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)

cv2.imshow("before", color)
cv2.imshow("after", better)
cv2.waitKey(0)
cv2.destroyAllWindows()

color = cv2.imread("img/yard_dark.jpg")
lab = cv2.cvtColor(color, cv2.COLOR_BGR2LAB)      
l, a, b = cv2.split(lab)
l = clahe.apply(l)                                
# L 밝기, a · b 색
# 밝기 채널만 고친다
better = cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)

cv2.imshow("color", color)
cv2.imshow("lab", better)
cv2.waitKey(0)
cv2.destroyAllWindows()