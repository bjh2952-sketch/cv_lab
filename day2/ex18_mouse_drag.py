import cv2

img = cv2.imread("img/board.jpg")
view = img.copy()          # 화면에 보여 줄 그림
start = None               # 누른 점. 끌고 있지 않으면 None
box = None                 # 고른 영역 (x, y, w, h)

def on_mouse(event, x, y, flags, param):
    global view, start, box
    if event == cv2.EVENT_LBUTTONDOWN:                 # ① 누른다: 시작점 기억
        start = (x, y)
    elif event == cv2.EVENT_MOUSEMOVE and start:       # ② 끈다: 사각형을 다시 그린다
        view = img.copy()
        cv2.rectangle(view, start, (x, y), (0, 0, 255), 2)
    elif event == cv2.EVENT_LBUTTONUP and start:       # ③ 뗀다: 영역 확정
        x0, y0 = min(start[0], x), min(start[1], y)
        box = (x0, y0, abs(x - start[0]), abs(y - start[1]))
        print("고른 영역 (x, y, w, h):", box)
        start = None

cv2.namedWindow("drag")
cv2.setMouseCallback("drag", on_mouse)

while True:
    cv2.imshow("drag", view)
    if cv2.waitKey(20) == ord("q"):
        break

cv2.destroyAllWindows()
