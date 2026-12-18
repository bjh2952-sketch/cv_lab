import cv2

img = cv2.imread("img/board.jpg")

# 끌어서 고르고 Space 또는 Enter
roi = cv2.selectROI("select", img, showCrosshair=False)
print(roi)

x, y, w, h = roi             # (왼쪽 위 x, 왼쪽 위 y, 너비, 높이)
if w > 0 and h > 0:          # c 로 취소하면 (0, 0, 0, 0)
    part = img[y:y + h, x:x + w]
    print(part.shape)
    cv2.imshow("part", part)
    cv2.waitKey(0)

cv2.destroyAllWindows()
