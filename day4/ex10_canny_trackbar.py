import cv2

gray = cv2.imread("img/board.jpg", cv2.IMREAD_GRAYSCALE)
blur = cv2.GaussianBlur(gray, (5, 5), 0)

def nothing(pos):
    pass

cv2.namedWindow("canny")
cv2.createTrackbar("low", "canny", 50, 500, nothing)
cv2.createTrackbar("high", "canny", 150, 500, nothing)

while True:
    low = cv2.getTrackbarPos("low", "canny")
    high = cv2.getTrackbarPos("high", "canny")

    edges = cv2.Canny(blur, low, high)
    cv2.imshow("canny", edges)

    if cv2.waitKey(30) == ord("q"):
        break

cv2.destroyAllWindows()
