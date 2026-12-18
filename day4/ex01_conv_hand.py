import numpy as np

img = np.array([[10, 10, 10, 90, 90],
                [10, 10, 10, 90, 90],
                [10, 10, 10, 90, 90],
                [10, 10, 10, 90, 90],
                [10, 10, 10, 90, 90]])

kernel = np.array([[-1, 0, 1],
                   [-1, 0, 1],
                   [-1, 0, 1]])

patch = img[0:3, 0:3]   # 왼쪽 위 3 × 3 조각
print(patch * kernel)   # 같은 자리끼리 곱한다
print((patch * kernel).sum())   # 모두 더한다

patch = img[0:3, 1:4]   # 오른쪽으로 한 칸 밀었다
print(patch * kernel)
print((patch * kernel).sum())

out = np.zeros((5, 5), int)

for i in range(1, 4):   # 가장자리는 건너뛴다
    for j in range(1, 4):
        patch = img[i-1:i+2, j-1:j+2]
        out[i, j] = (patch * kernel).sum()

print(out)

import cv2

res = cv2.filter2D(img.astype(np.float32), -1, kernel)
print(res[1:4, 1:4])   # 가운데 3 × 3 은 손계산과 같다
