import cv2
import numpy as np

fg = cv2.imread("img/worker_green.png")           # 초록 천 앞의 작업자
bg = cv2.imread("img/board.jpg")                  # 새 배경
bg = cv2.resize(bg, (fg.shape[1], fg.shape[0]))   # 크기를 맞춘다

hsv = cv2.cvtColor(fg, cv2.COLOR_BGR2HSV)
green = cv2.inRange(hsv, np.array([45, 80, 60]), np.array([75, 255, 255]))
person = cv2.bitwise_not(green)                   # 초록이 아닌 곳 = 사람

front = cv2.bitwise_and(fg, fg, mask=person)      # 사람만
back = cv2.bitwise_and(bg, bg, mask=green)        # 배경에서 사람 자리를 비운다
result = cv2.add(front, back)                     # 둘을 더한다

cv2.imshow("fg", fg)
cv2.imshow("green mask", green)
cv2.imshow("result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
