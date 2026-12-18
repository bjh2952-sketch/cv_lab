# 연습 5 — 불량 위치에 번호 도장 찍기
#   왼쪽 버튼: 누른 곳에 번호가 붙은 빨간 원을 찍는다 (1, 2, 3 …)
#   오른쪽 버튼: 마지막에 찍은 것을 취소한다
#   s 저장 · c 모두 지우기 · q 끝내기
#   기대 결과: 찍은 곳마다 번호 원, 왼쪽 위에 "NG: 3" 처럼 개수
import cv2

img = cv2.imread("img/board.jpg")
view = img.copy()
marks = []                 # 찍은 점들 [(x, y), …]
RED, WHITE = (0, 0, 255), (255, 255, 255)
FONT = cv2.FONT_HERSHEY_SIMPLEX


def redraw():
    """marks 에 든 점을 처음부터 다시 그린다."""
    global view
    view = img.copy()
    # TODO 3: 점마다 반지름 18 의 빨간 원(두께 2)을 그리고, 옆에 번호를 쓴다. 번호는 1 부터.

    # TODO 4: 왼쪽 위에 검은 바탕을 깔고 "NG: 개수" 를 흰 글씨로 쓴다.


def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        # TODO 1: 누른 점을 marks 에 넣고 다시 그린다.
        pass
    elif event == cv2.EVENT_RBUTTONDOWN:
        # TODO 2: marks 가 비어 있지 않으면 마지막 점을 빼고 다시 그린다.
        pass


cv2.namedWindow("stamp")
cv2.setMouseCallback("stamp", on_mouse)
redraw()

while True:
    cv2.imshow("stamp", view)
    key = cv2.waitKey(20)
    if key == ord("q"):
        break
    elif key == ord("c"):
        # TODO 5: 모두 지운다.
        pass
    elif key == ord("s"):
        cv2.imwrite("out/prac5_stamp.png", view)
        print("저장: out/prac5_stamp.png", marks)

cv2.destroyAllWindows()
