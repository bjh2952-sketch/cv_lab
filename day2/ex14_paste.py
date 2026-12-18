import cv2

img = cv2.imread("img/board.jpg")

chip = img[375:475, 345:495].copy()        # 칩을 떼어 내서
big = cv2.resize(chip, None, fx=2, fy=2)   # 두 배로 키우고
h, w = big.shape[:2]
img[10:10 + h, 10:10 + w] = big            # 왼쪽 위에 붙인다
cv2.rectangle(img, (10, 10), (10 + w, 10 + h), (0, 255, 255), 2)
cv2.rectangle(img, (345, 375), (495, 475), (0, 255, 255), 2)

cv2.imshow("zoom", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
