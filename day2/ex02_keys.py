import cv2

img = cv2.imread("img/board.jpg")
cv2.imshow("key test", img)

while True:
    key = cv2.waitKey(0)           # 눌린 키의 번호가 온다
    print(key)
    if key == 27:                  # 27 = Esc
        break

cv2.destroyAllWindows()

print(ord("a"), ord("A"), ord("1"), ord(" "))
print(chr(97), chr(113))
