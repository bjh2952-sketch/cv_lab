import cv2

img = cv2.imread("img/board.jpg")
cv2.imshow("wait", img)

key = cv2.waitKey(2000)            # 2초(2000ms)만 기다린다
if key == -1:
    print("아무 키도 누르지 않았다:", key)
elif key == ord("q"):
    exit(0)

cv2.destroyAllWindows()
