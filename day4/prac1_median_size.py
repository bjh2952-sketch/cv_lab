# 연습 1 · 미디언 필터의 커널 크기 고르기
#   검사 카메라 사진에 점 잡음(소금 · 후추)이 끼었다. 미디언 필터로 지우는데,
#   커널이 너무 작으면 점이 남고 너무 크면 사진이 뭉개진다. 가장 알맞은 크기를 숫자로 고른다.
#   기대 결과: 커널 3, 5, 9, 15 의 「깨끗한 사진과의 평균 차이」 가 출력되고,
#             그중 차이가 가장 작은 크기가 「가장 좋은 커널 크기: 5」 가 나온다.
import cv2
import numpy as np

clean = cv2.imread("img/plate.jpg", cv2.IMREAD_GRAYSCALE)

# 검사 카메라에 심하게 낀 점 잡음을 흉내 낸다 (화소의 30%)
rng = np.random.default_rng(0)
r = rng.random(clean.shape)
noisy = clean.copy()
noisy[r < 0.15] = 0
noisy[r > 0.85] = 255

def diff(a):   # 깨끗한 사진과의 평균 차이
    return float(cv2.absdiff(a, clean).mean())

print("잡음 사진:", round(diff(noisy), 2))

best_k, best_d = 0, 999.0
for k in (3, 5, 9, 15): # 하이퍼파라미터 튜닝
    # [TODO 1] noisy 에 커널 크기 k 의 미디언 필터를 적용하고, diff() 로 차이 d 를 구한다
    d = diff(cv2.medianBlur(noisy, k))
    print("커널", k, ":", round(d, 2))
    # [TODO 2] d 가 best_d 보다 작으면 best_k, best_d 를 바꾼다
    if d < best_d:
        best_k, best_d = k, d

print("가장 좋은 커널 크기:", best_k)

# [TODO 3] 가장 좋은 크기로 다시 필터를 적용해 result 에 담는다
result = cv2.medianBlur(noisy, best_k)
cv2.imwrite("out/prac1_result.png", result)
cv2.imshow("noisy", noisy)
cv2.imshow("result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
