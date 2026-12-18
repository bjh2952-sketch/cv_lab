# 연습 2 · 채널 하나만 남기기
#   기판 사진에서 파랑만 / 초록만 / 빨강만 남긴 사진 세 장을 만들어 옆으로 이어 붙인다.
#   기대 결과: 왼쪽부터 파란 사진 · 초록 사진 · 빨간 사진이 한 창에 나오고 out/p2_channels.png 로 저장된다
import cv2, os
import numpy as np

img = cv2.imread(r"C:\cv_lab\img\board.jpg")
b, g, r = cv2.split(img)
zero = np.zeros_like(b)                # 같은 크기의 0 으로 채운 한 장

only_b = cv2.merge([b, zero, zero])   # [TODO] 파랑 채널만 남기고 나머지는 zero 로 합친다
only_g = cv2.merge([zero, g, zero])   # [TODO] 초록 채널만 남긴다
only_r = cv2.merge([zero, zero, r])   # [TODO] 빨강 채널만 남긴다 (순서는 B, G, R)

strip = np.hstack([only_b, only_g, only_r])   # 옆으로 이어 붙인다
print(strip.shape)

os.makedirs("out", exist_ok=True)
cv2.imwrite('out/p2_channels.png', strip)   # [TODO] out/p2_channels.png 로 저장한다
cv2.imshow("channels", strip)
cv2.waitKey(0)
cv2.destroyAllWindows()
