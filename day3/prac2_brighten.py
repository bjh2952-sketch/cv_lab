# 연습 2 · 어두운 CCTV 를 밝히는 세 가지 방법
#   더하기 · 곱하기 · 평활화로 밝힌 결과를 숫자(평균 · 표준편차 · 포화 비율)로 비교한다.
#   기대 결과: 더하기는 표준편차가 그대로(15), 곱하기는 포화가 생기고(1.9%),
#             평활화의 표준편차가 가장 크다(73).
import cv2
import numpy as np

def report(name, img):
    sat = np.count_nonzero(img == 255) / img.size * 100   # 255 로 포화된 화소
    print(name, "평균", round(img.mean()), "표준편차", round(img.std()),
          "포화", round(sat, 1), "%")

dark = cv2.imread("img/yard_dark.jpg", cv2.IMREAD_GRAYSCALE)

# [TODO 1] 모든 화소에 100 을 더한다 (255 에서 멈추는 덧셈)
plus = cv2.add(dark, 100)

# [TODO 2] 모든 화소에 4 를 곱한다 (0 ~ 255 로 포화)
times = cv2.convertScaleAbs(dark, alpha=4)

# [TODO 3] 히스토그램 평활화를 한다
equal = cv2.equalizeHist(dark)

report("원본  ", dark)
report("더하기", plus)
report("곱하기", times)
report("평활화", equal)

cv2.imshow("dark", dark)
cv2.imshow("plus", plus)
cv2.imshow("times", times)
cv2.imshow("equal", equal)
cv2.waitKey(0)
cv2.destroyAllWindows()
