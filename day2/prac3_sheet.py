# 연습 3 — 검사 사진 모아 보기
#   사진 네 장을 320 x 240 으로 줄여 2 x 2 로 붙인 한 장을 만든다. 칸마다 파일 이름을 적는다.
#   기대 결과: (480, 640, 3) 크기의 한 장. out/prac3_sheet.png 로 저장된다.
import cv2
import numpy as np

names = ["board.jpg", "plate.jpg", "stuff.jpg", "worker_green.png"]
TW, TH = 320, 240                                  # 한 칸의 너비, 높이
WHITE = (255, 255, 255)
sheet = np.zeros((TH * 2, TW * 2, 3), np.uint8)    # 검은 바탕

for i, name in enumerate(names):
    img = cv2.imread("img/" + name)
    # TODO 1: img 를 (TW, TH) 크기로 줄인다. 줄일 때 쓰는 보간법을 고른다.
    small = None
    # TODO 2: i 번째 칸의 왼쪽 위 좌표 (x, y) 를 구한다. 열은 i % 2, 행은 i // 2.
    x, y = 0, 0
    # TODO 3: sheet 의 그 칸에 small 을 붙인다. (슬라이싱)

    # TODO 4: 칸의 왼쪽 위에 검은 이름표 바탕(너비 200, 높이 26)을 깔고 파일 이름을 쓴다.

    # TODO 5: 칸의 테두리를 흰 선(두께 1)으로 그린다.

print(sheet.shape)
cv2.imwrite("out/prac3_sheet.png", sheet)
cv2.imshow("sheet", sheet)
cv2.waitKey(0)
cv2.destroyAllWindows()
