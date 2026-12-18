import cv2
import numpy as np

img = cv2.imread("img/board.jpg")
img = cv2.resize(img, None, fx=0.5, fy=0.5)

K = {
    "1": np.array([[0, 0, 0], [0, 1, 0], [0, 0, 0]]),   # 그대로
    "2": np.ones((5, 5)) / 25,   # 평균
    "3": np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]]),   # 샤프닝
    "4": np.array([[-2, -1, 0], [-1, 1, 1], [0, 1, 2]]),   # 엠보싱
    "5": np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]]),  # 윤곽선
}
name = "1"

while True:
    out = cv2.filter2D(img, -1, K[name])
    cv2.putText(out, name, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 0, 255), 2)
    cv2.imshow("myfilter", out)

    key = cv2.waitKey(0)   # 키를 누를 때까지 기다린다
    if key == ord("q"):
        break
    if 0 < key < 256 and chr(key) in K:
        name = chr(key)   # 누른 숫자의 커널로 바꾼다

cv2.destroyAllWindows()
