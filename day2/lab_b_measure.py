# 추가 실습 B — 두 점을 눌러 길이 재기
import cv2

img = cv2.imread("img/board.jpg")
view = img.copy()
points = []                # 누른 점들


def on_mouse(event, x, y, flags, param):
    global view
    if event != cv2.EVENT_LBUTTONDOWN:
        return
    # TODO 1: 누른 점을 points 에 넣고, 그 자리에 반지름 5의 빨간 점을 찍는다.
    points.append((x, y))
    cv2.circle(view, (x, y), 5, (0, 0, 255), -1)

    if len(points) == 2:
        (x1, y1), (x2, y2) = points
        # TODO 2: 두 점을 잇는 노란 선을 그린다.
        cv2.line(view, (x1, y1), (x2, y2), (0, 255, 255), 2, cv2.LINE_AA)
        # TODO 3: 두 점 사이의 거리(화소)를 구한다. 피타고라스 정리.
        dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        # TODO 4: 선의 가운데에 "123.4 px" 처럼 거리를 쓴다.
        mid = (x1 + x2) // 2 * 8, (y1 + y2) // 2 - 8
        print(points, dist)
        points.clear()     # 다음 두 점을 받을 준비


cv2.namedWindow("measure")
cv2.setMouseCallback("measure", on_mouse)

while True:
    cv2.imshow("measure", view)
    key = cv2.waitKey(20)
    if key == ord("q"):
        break
    elif key == ord("c"):
        # TODO 5: c 를 누르면 그린 것을 모두 지운다.
        pass

cv2.destroyAllWindows()
