import cv2
import numpy as np

gray = cv2.imread("img/stuff.jpg", cv2.IMREAD_GRAYSCALE)

rng = np.random.default_rng(0) # 0은 시드넘버
r = rng.random(gray.shape)   # 화소마다 0 ~ 1 사이의 난수
noisy = gray.copy()
noisy[r < 0.03] = 0   # 3% 는 검은 점 (후추)
noisy[r > 0.97] = 255   # 3% 는 흰 점 (소금)

g = cv2.GaussianBlur(noisy, (5, 5), 0)
m = cv2.medianBlur(noisy, 5)   # 5 × 5 안의 중앙값

cv2.imshow("noisy", noisy)
cv2.imshow("gaussian", g)
cv2.imshow("median", m)
cv2.waitKey(0)
cv2.destroyAllWindows()

def diff(a):   # 깨끗한 사진과의 평균 차이
    return np.abs(a.astype(int) - gray).mean().round(1)

print("잡음 낀 사진 :", diff(noisy))
print("가우시안    :", diff(g))
print("미디언      :", diff(m))
