import os
import cv2
import numpy as np

img = cv2.imread("img/board.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)     # 컬러 → 흑백
print(img.shape, "→", gray.shape)

b, g, r = img[100, 200]
print("평균        :", (int(b) + int(g) + int(r)) // 3)
print("가중합      :", round(0.114 * b + 0.587 * g + 0.299 * r))
print("cvtColor 값 :", gray[100, 200])

back = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)    # 흑백 → 3채널
print(gray.shape, "→", back.shape)
print(back[100, 200])                            # 세 칸에 같은 값. 색이 돌아오지는 않는다

os.makedirs("out", exist_ok=True)                # 결과를 담을 out 폴더

ok = cv2.imwrite("out/board_gray.png", gray)     # 확장자가 형식을 정한다
print(ok)
if cv2.imwrite("out/board_gray.jpg", gray):
    print("image save done")
else:
    print("image save failed")

cv2.imwrite("out/board.png", img)
cv2.imwrite("out/board_q95.jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 95])
cv2.imwrite("out/board_q10.jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 10])

for name in ["board.png", "board_q95.jpg", "board_q10.jpg"]:
    print(name, os.path.getsize("out/" + name) // 1024, "KB")
