import cv2
import numpy as np

a = np.array([[100, 200, 250]], np.uint8)

print(a + 10)             # NumPy 덧셈: 255 를 넘으면 0 부터 다시
print(cv2.add(a, 10))     # OpenCV 덧셈: 255 에서 멈춘다 (포화)
print(cv2.subtract(a, 150))   # 뺄셈은 0 에서 멈춘다

gray = cv2.imread("img/yard.jpg", cv2.IMREAD_GRAYSCALE)

wrong = gray + 80             # 밝은 곳이 넘쳐서 검게 된다
right = cv2.add(gray, 80)     # 밝은 곳은 255 에서 멈춘다

cv2.imshow("gray", gray)
cv2.imshow("gray + 80", wrong)
cv2.imshow("cv2.add(gray, 80)", right)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 결과 = alpha × 화소 + beta  (0 ~ 255 로 포화)
high = cv2.convertScaleAbs(gray, alpha=1.8, beta=-80)
low = cv2.convertScaleAbs(gray, alpha=0.4, beta=70)

for name, im in [("원본", gray), ("대비 ↑", high), ("대비 ↓", low)]:
    print(name, "평균", round(im.mean()), "표준편차", round(im.std()))

cv2.imshow("gray", gray)
cv2.imshow("high", high)
cv2.imshow("low", low)
cv2.waitKey(0)
cv2.destroyAllWindows()
