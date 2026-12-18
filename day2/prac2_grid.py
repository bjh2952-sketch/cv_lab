# 연습 2 — 좌표 눈금 그리기
#   사진 위에 80 화소 간격의 눈금선과 좌표 숫자를 그린다. 부품의 위치를 눈으로 읽을 수 있다.
#   기대 결과: 세로선 8개 · 가로선 6개 · 위쪽에 x 좌표, 왼쪽에 y 좌표 · 칩 모서리에 (345, 375)
import cv2

img = cv2.imread("img/board.jpg")
h, w = img.shape[:2]
STEP = 80
WHITE, YELLOW, RED = (255, 255, 255), (0, 255, 255), (0, 0, 255)
FONT = cv2.FONT_HERSHEY_SIMPLEX

for x in range(0, w, STEP):
    # TODO 1: x 위치에 위에서 아래까지 흰 세로선(두께 1)을 긋는다.

    # TODO 2: 선의 맨 위 오른쪽 (x + 4, 16) 에 x 값을 노란 글씨(크기 0.5)로 쓴다.
    pass

for y in range(0, h, STEP):
    # TODO 3: y 위치에 왼쪽에서 오른쪽까지 흰 가로선(두께 1)을 긋는다.

    # TODO 4: 선의 왼쪽 끝 아래 (4, y + 34) 에 y 값을 노란 글씨로 쓴다.
    pass

# TODO 5: 칩의 왼쪽 위 모서리 (345, 375) 에 빨간 점을 찍고, 옆에 "(345, 375)" 라고 쓴다.
px, py = 345, 375

cv2.imwrite("out/prac2_grid.png", img)
cv2.imshow("grid", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
