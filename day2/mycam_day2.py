# mycam.py — 나만의 카메라 앱 (2일차: 마우스로 끈 영역을 확대해서 보여 준다)
#   s 사진 저장 · r 녹화 · c 고른 영역 지우기 · q 끝내기
import os
import time
import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # 카메라가 없으면 "video/cctv.avi"
os.makedirs("out", exist_ok=True)

writer = None      # 녹화 중이 아니면 None
start = None       # 마우스를 누른 점. 끌고 있지 않으면 None
cur = None         # 끌고 있는 지금 점
box = None         # 고른 영역 (x, y, w, h)


def on_mouse(event, x, y, flags, param):
    global start, cur, box
    x, y = max(x, 0), max(y, 0)                    # 창 밖으로 나가도 0 아래로는 안 간다
    if event == cv2.EVENT_LBUTTONDOWN:             # 누른다: 새로 고르기 시작
        start, cur, box = (x, y), (x, y), None
    elif event == cv2.EVENT_MOUSEMOVE and start:   # 끈다
        cur = (x, y)
    elif event == cv2.EVENT_LBUTTONUP and start:   # 뗀다: 영역 확정
        w, h = abs(x - start[0]), abs(y - start[1])
        if w > 10 and h > 10:                      # 너무 작으면 무시
            box = (min(start[0], x), min(start[1], y), w, h)
        start = None


def draw_zoom(view, frame, box):
    x, y, w, h = box
    roi = frame[y:y + h, x:x + w]                  # 고른 영역 (지금 장면에서)
    h, w = roi.shape[:2]
    k = min(300 / w, 220 / h)                      # 300 x 220 안에 들어가는 배율
    zoom = cv2.resize(roi, None, fx=k, fy=k)
    zh, zw = zoom.shape[:2]
    x2 = view.shape[1] - 10                        # 오른쪽 위 구석에 붙인다
    view[10:10 + zh, x2 - zw:x2] = zoom
    cv2.rectangle(view, (x2 - zw, 10), (x2, 10 + zh), (0, 255, 255), 2)
    cv2.rectangle(view, (x, y), (x + w, y + h), (0, 255, 255), 2)


cv2.namedWindow("mycam")
cv2.setMouseCallback("mycam", on_mouse)

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)

    if writer is not None:                 # 녹화 중이면 파일에 쓴다
        writer.write(frame)

    view = frame.copy()                    # 표시는 복사본에 그린다
    if start:                              # 끄는 중: 빨간 사각형
        cv2.rectangle(view, start, cur, (0, 0, 255), 2)
    if box:                                # 고른 영역이 있으면 확대해서 보여 준다
        draw_zoom(view, frame, box)
    if writer is not None:
        cv2.circle(view, (30, 30), 12, (0, 0, 255), -1)   # 빨간 점

    cv2.imshow("mycam", view)
    key = cv2.waitKey(1)

    if key == ord("q"):
        break
    elif key == ord("c"):                  # 고른 영역 지우기
        box = None
    elif key == ord("s"):                  # 사진 한 장 저장
        name = time.strftime("out/photo_%H%M%S.png")
        cv2.imwrite(name, frame)
        print("저장:", name)
    elif key == ord("r"):                  # 녹화 시작 / 정지
        if writer is None:
            h, w = frame.shape[:2]
            name = time.strftime("out/video_%H%M%S.mp4")
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(name, fourcc, 30, (w, h))
            print("녹화 시작:", name)
        else:
            writer.release()
            writer = None
            print("녹화 끝")

if writer is not None:
    writer.release()
cap.release()
cv2.destroyAllWindows()
