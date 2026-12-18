import cv2

img = cv2.imread("img/board.jpg")

def on_scale(pos):                # pos = 막대의 새 값
    scale = max(pos, 10) / 100    # 10% 아래로는 안 가게
    view = cv2.resize(img, None, fx=scale, fy=scale)
    cv2.imshow("scale", view)

cv2.namedWindow("scale")
cv2.createTrackbar("percent", "scale", 100, 200, on_scale)
on_scale(100)                     # 처음 한 번은 직접 부른다

cv2.waitKey(0)
cv2.destroyAllWindows()
