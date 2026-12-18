# 연습 1 — 기울어진 기판 바로 세우기 ([TODO] 를 채운다)
#   컨베이어 위의 기판이 12도 기울어져 찍혔다. 반대 방향으로 돌려 바로 세운다.
#   기대 결과: tilted 창은 기울어진 기판, fixed 창은 바로 선 기판 (네 귀퉁이는 잘려서 검다)
#             터미널에 (480, 640, 3) (480, 640, 3)
import cv2

img = cv2.imread("img/board.jpg")
h, w = img.shape[:2]
center = (w / 2, h / 2)

# 기울어진 사진을 만든다 (여기는 그대로 둔다)
M = cv2.getRotationMatrix2D(center, 12, 1.0)
tilted = cv2.warpAffine(img, M, (w, h))

# [TODO 1] 반대 방향으로 12도 돌리는 행렬 M2 를 만든다 (중심과 배율은 위와 같다)
M2 = cv2.getRotationMatrix2D(center, -12, 1.0)

# [TODO 2] tilted 를 M2 로 돌려 fixed 를 만든다
fixed = cv2.warpAffine(tilted, M2, (w, h))

print(tilted.shape, fixed.shape)
cv2.imshow("tilted", tilted)
cv2.imshow("fixed", fixed)
cv2.waitKey(0)
cv2.destroyAllWindows()
