import cv2
import numpy as np

cat = cv2.imread("img/chelsea.png")
print(cat.shape)

small = cat[::8, ::8]                  # 8칸마다 한 점만 남긴다 (NumPy 슬라이싱)
print(small.shape)

cv2.imshow("cat", cat)
cv2.imshow("small", small)
cv2.waitKey(0)
cv2.destroyAllWindows()

gray = cv2.cvtColor(cat, cv2.COLOR_BGR2GRAY)

L = 4                                  # 밝기를 4단계로만 표현한다
gap = 256 // L                         # 한 단계의 폭 = 64
q = gray // gap * gap                  # 0, 64, 128, 192 중 하나가 된다

print(np.unique(gray).size, "단계 →", np.unique(q).size, "단계")
print(np.unique(q))
