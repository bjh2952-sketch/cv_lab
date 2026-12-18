import cv2
import numpy as np

img = cv2.imread("img/smarties.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

def nothing(pos):
    pass

cv2.namedWindow("find")
for name, start, top in [("H min", 0, 179), ("H max", 179, 179),
                         ("S min", 0, 255), ("S max", 255, 255),
                         ("V min", 0, 255), ("V max", 255, 255)]:
    cv2.createTrackbar(name, "find", start, top, nothing)

while True:
    v = [cv2.getTrackbarPos(n, "find") for n in
         ["H min", "S min", "V min", "H max", "S max", "V max"]]
    mask = cv2.inRange(hsv, np.array(v[:3]), np.array(v[3:]))

    cv2.imshow("find", cv2.bitwise_and(img, img, mask=mask))
    key = cv2.waitKey(30)
    if key == ord("p"):                   # 지금 범위를 출력
        print("lower =", v[:3], " upper =", v[3:])
    elif key == ord("q"):
        break

cv2.destroyAllWindows()
