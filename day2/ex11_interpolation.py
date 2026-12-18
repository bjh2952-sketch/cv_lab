import cv2

img = cv2.imread("img/board.jpg")
part = img[255:285, 195:235]                 # 30 x 40 의 작은 조각
print(part.shape)

big_n = cv2.resize(part, None, fx=10, fy=10, interpolation=cv2.INTER_NEAREST)
big_l = cv2.resize(part, None, fx=10, fy=10, interpolation=cv2.INTER_LINEAR)
big_c = cv2.resize(part, None, fx=10, fy=10, interpolation=cv2.INTER_CUBIC)
print(big_n.shape)

cv2.imshow("NEAREST", big_n)
cv2.imshow("LINEAR", big_l)
cv2.imshow("CUBIC", big_c)
cv2.waitKey(0)
cv2.destroyAllWindows()
