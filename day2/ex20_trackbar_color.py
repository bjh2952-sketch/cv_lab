import cv2
import numpy as np

def nothing(pos):                  # 트랙바가 움직일 때 불리는 함수 (할 일 없음)
    pass

cv2.namedWindow("palette")
# 이름, 창, 처음 값, 최댓값, 함수
cv2.createTrackbar("B", "palette", 0, 255, nothing)
cv2.createTrackbar("G", "palette", 0, 255, nothing)
cv2.createTrackbar("R", "palette", 0, 255, nothing)

while True:
    b = cv2.getTrackbarPos("B", "palette")     # 지금 막대의 값
    g = cv2.getTrackbarPos("G", "palette")
    r = cv2.getTrackbarPos("R", "palette")

    canvas = np.full((200, 480, 3), (b, g, r), np.uint8)
    inv = (255 - b, 255 - g, 255 - r)                  # 글자는 반대 색으로
    cv2.putText(canvas, f"B={b} G={g} R={r}", (20, 110),
                cv2.FONT_HERSHEY_SIMPLEX, 1.0, inv, 2)
    cv2.imshow("palette", canvas)
    if cv2.waitKey(30) == ord("q"):
        break

cv2.destroyAllWindows()
