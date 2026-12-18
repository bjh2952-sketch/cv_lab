import cv2
import numpy as np

yard = cv2.imread("img/yard.jpg")
hsv = cv2.cvtColor(yard, cv2.COLOR_BGR2HSV)

orange = cv2.inRange(hsv, (5, 120, 120), (22, 255, 255))
yellow = cv2.inRange(hsv, (23, 80, 150), (35, 255, 255))
mask = cv2.bitwise_or(orange, yellow)     # 주황 또는 노랑

found = cv2.bitwise_and(yard, yard, mask=mask)
ratio = cv2.countNonZero(mask) / mask.size * 100
print("안전색:", cv2.countNonZero(mask), "개,", round(ratio, 2), "%")

cv2.imshow("yard", yard)
cv2.imshow("found", found)
cv2.waitKey(0)
cv2.destroyAllWindows()

candy = cv2.imread("img/smarties.png")
hsv = cv2.cvtColor(candy, cv2.COLOR_BGR2HSV)

red_a = cv2.inRange(hsv, (0, 120, 80), (6, 255, 255))
red_b = cv2.inRange(hsv, (170, 120, 80), (179, 255, 255))
red = cv2.bitwise_or(red_a, red_b)                # 빨강은 양쪽 끝에 있다

cv2.imshow("candy", candy)
cv2.imshow("H 0 ~ 6", red_a)
cv2.imshow("H 170 ~ 179", red_b)
cv2.imshow("red", cv2.bitwise_and(candy, candy, mask=red))
cv2.waitKey(0)
cv2.destroyAllWindows()
