import cv2

img = cv2.imread("img/board.jpg")

def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:             # 왼쪽 버튼을 누른 순간
        b, g, r = img[y, x]                        # 배열은 [행, 열] = [y, x]
        print(f"({x}, {y})  B={b} G={g} R={r}")
        cv2.circle(img, (x, y), 5, (0, 0, 255), -1)
        cv2.putText(img, f"({x},{y})", (x + 8, y - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1, cv2.LINE_AA)

cv2.namedWindow("click")
cv2.setMouseCallback("click", on_mouse)            # 이 창의 마우스 일을 on_mouse 에게

while True:
    cv2.imshow("click", img)
    if cv2.waitKey(20) == ord("q"):
        break

cv2.destroyAllWindows()
