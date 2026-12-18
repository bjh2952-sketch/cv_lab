import cv2

img = cv2.imread("img/board.jpg")

roi = img[375:475, 345:495]                  # 자른 것은 원본의 일부를 「가리킨다」
roi[:] = (0, 0, 255)                         # 자른 쪽을 빨갛게 칠하면
cv2.imshow("img", img)                       # 원본도 빨개진다

img2 = cv2.imread("img/board.jpg")
safe = img2[375:475, 345:495].copy()         # .copy() 로 따로 떼어 낸다
safe[:] = (0, 0, 255)
cv2.imshow("img2", img2)                     # 원본은 그대로다

cv2.waitKey(0)
cv2.destroyAllWindows()
