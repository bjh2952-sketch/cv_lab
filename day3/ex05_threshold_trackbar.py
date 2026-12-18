import cv2

gray = cv2.imread("img/coins.png", cv2.IMREAD_GRAYSCALE)

def nothing(pos):
    pass

cv2.namedWindow("threshold")
cv2.createTrackbar("t", "threshold", 128, 255, nothing)

while True:
    t = cv2.getTrackbarPos("t", "threshold")
    ret, binary = cv2.threshold(gray, t, 255, cv2.THRESH_BINARY)

    cv2.imshow("threshold", binary)
    if cv2.waitKey(30) == ord("q"):
        break

cv2.destroyAllWindows()
