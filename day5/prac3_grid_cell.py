# 연습 3 — 비스듬히 찍힌 표에서 칸 하나 꺼내기 ([TODO] 를 채운다)
#   비스듬히 찍힌 9 × 9 표(img/sudoku.png)를 450 × 450 으로 펴고, 4번째 줄 8번째 칸을 잘라 낸다.
#   (펴고 나면 한 칸이 정확히 50 × 50 이다. 현장의 점검표 · 계기판 눈금도 같은 방법으로 읽는다)
#   기대 결과: flat 창에 편 표와 빨간 상자, cell 창에 숫자 9 가 든 칸. 터미널에 (450, 450, 3) (50, 50, 3)
import cv2
import numpy as np

img = cv2.imread("img/sudoku.png")
# 표의 네 귀퉁이: 왼쪽 위 → 오른쪽 위 → 오른쪽 아래 → 왼쪽 아래
src = np.float32([[72, 85], [491, 68], [520, 521], [34, 515]])
W, H = 450, 450
ROW, COL = 3, 7                      # 0부터 센다: 4번째 줄, 8번째 칸

# [TODO 1] 펴진 뒤의 네 귀퉁이 dst 를 만든다 (src 와 같은 순서)
dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
# [TODO 2] 변환 행렬 M 을 구하고, 사진을 (W, H) 크기로 펴서 flat 을 만든다
M = cv2.getPerspectiveTransform(src, dst)
flat = cv2.warpPerspective(img, M, (W, H))

# [TODO 3] flat 에서 ROW 줄 COL 칸(한 칸 50 × 50)을 잘라 cell 에 담는다
cell = flat[ROW * 50:(ROW +1) * 50, COL * 50:(COL + 1) * 50].copy()

print(flat.shape, cell.shape)
cv2.rectangle(flat, (COL * 50, ROW * 50), ((COL + 1) * 50, (ROW + 1) * 50), (0, 0, 255), 3)
cv2.imshow("flat", flat)
cv2.imshow("cell", cell)
cv2.waitKey(0)
cv2.destroyAllWindows()
