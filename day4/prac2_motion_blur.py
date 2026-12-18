# 연습 2 · 움직임 흐림(모션 블러) 커널 만들기
#   컨베이어가 빨리 움직이면 사진이 한쪽 방향으로 번진다. 그 번짐을 커널로 흉내 낸다.
#   15 × 15 커널에서 가운데 가로줄만 1/15 이면 가로로, 대각선만 1/15 이면 대각선으로 번진다.
#   기대 결과: 두 커널의 합이 모두 1.0 으로 출력되고(밝기가 그대로),
#             horizontal 창은 가로로, diagonal 창은 대각선으로 번진 기판 사진이 나온다.
import cv2
import numpy as np

img = cv2.imread("img/board.jpg")
n = 15

# [TODO 1] n × n 의 0 으로 찬 커널(np.float32)을 만들고, 가운데 가로줄(n // 2 번 행)을 1 / n 로 채운다
k_h = np.zeros((n, n), np.float32)
k_h[ n // 2, :]

# [TODO 2] 대각선만 1 / n 인 커널을 만든다 (힌트: np.eye)
k_d = np.eye(n, dtype=np.float32) / n
print(k_h)
print('=' * 30)

print("가로 커널의 합:", round(float(k_h.sum()), 2))
print("대각선 커널의 합:", round(float(k_d.sum()), 2))

# [TODO 3] cv2.filter2D 로 두 커널을 img 에 적용한다
move_h = cv2.filter2D(img, -1, k_h)
move_d = cv2.filter2D(img, -1, k_d)

cv2.imwrite("out/prac2_result.png", move_h)
cv2.imshow("origin", img[120:360, 160:480])
cv2.imshow("horizontal", move_h[120:360, 160:480])
cv2.imshow("diagonal", move_d[120:360, 160:480])
cv2.waitKey(0)
cv2.destroyAllWindows()
