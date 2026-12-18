import cv2

img = cv2.imread("img/board.jpg")

lr = cv2.flip(img, 1)        # 1: 좌우
ud = cv2.flip(img, 0)        # 0: 상하
both = cv2.flip(img, -1)     # -1: 좌우 + 상하

cv2.imshow("flip 1", lr)
cv2.imshow("flip 0", ud)
cv2.imshow("flip -1", both)
cv2.waitKey(0)
cv2.destroyAllWindows()
