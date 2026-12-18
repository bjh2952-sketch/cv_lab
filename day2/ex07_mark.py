import cv2

img = cv2.imread("img/board.jpg")
RED, GREEN, WHITE = (0, 0, 255), (0, 200, 0), (255, 255, 255)
FONT = cv2.FONT_HERSHEY_SIMPLEX

# 검사 영역 1: 정상 (초록 테두리 + 이름표)
cv2.rectangle(img, (345, 375), (495, 475), GREEN, 3)
cv2.rectangle(img, (345, 345), (425, 375), GREEN, -1)       # 이름표 바탕
cv2.putText(img, "OK", (352, 368), FONT, 0.8, WHITE, 2, cv2.LINE_AA)

# 검사 영역 2: 불량 (빨간 테두리 + 이름표)
cv2.rectangle(img, (30, 190), (110, 290), RED, 3)
cv2.rectangle(img, (30, 160), (110, 190), RED, -1)
cv2.putText(img, "NG", (37, 183), FONT, 0.8, WHITE, 2, cv2.LINE_AA)

cv2.imshow("inspect", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
