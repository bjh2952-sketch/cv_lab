import cv2

cap = cv2.VideoCapture("video/cctv.avi")   # 카메라로 하려면 (0, cv2.CAP_DSHOW)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

LIMIT = 2.0                     # 구역 안에서 달라진 화소가 이 비율(%)보다 많으면 움직임
roi = None                      # 드래그로 정한 구역 (x1, y1, x2, y2). 처음에는 없다
start = cur = None              # 마우스를 누른 위치 · 지금 마우스 위치
dragging = False                # 지금 끌고 있는 중인가
prev = None                     # 바로 앞 장의 구역
total = 0


def on_mouse(event, x, y, flags, param):
    global roi, start, cur, dragging, prev
    x = min(max(x, 0), W - 1)               # 마우스가 창 밖으로 나가도 화면 안의 값으로
    y = min(max(y, 0), H - 1)
    if event == cv2.EVENT_LBUTTONDOWN:      # 누르면 시작점을 기억하고 끌기 시작
        start, cur, dragging = (x, y), (x, y), True
    elif event == cv2.EVENT_MOUSEMOVE and dragging:
        cur = (x, y)                        # 끄는 동안 현재 위치를 계속 갱신
    elif event == cv2.EVENT_LBUTTONUP and dragging:
        dragging = False
        x1, x2 = sorted((start[0], x))      # 어느 방향으로 끌어도 (왼쪽 위, 오른쪽 아래) 순서로 정리
        y1, y2 = sorted((start[1], y))
        if x2 - x1 > 10 and y2 - y1 > 10:   # 너무 작은 구역(실수로 클릭)은 무시
            roi = (x1, y1, x2, y2)
            prev = None                     # 구역이 바뀌었으니 앞 장 기록은 버린다


cv2.namedWindow("zone")
cv2.setMouseCallback("zone", on_mouse)

while True:
    ok, frame = cap.read()
    if not ok:
        break

    moving = False
    count, ratio = 0, 0.0
    if roi is not None:                     # 구역이 정해진 뒤에만 계산한다
        x1, y1, x2, y2 = roi

        # [TODO 1] 흑백 + 블러 한 뒤, 구역만 잘라 zone 에 담는다
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (5, 5), 0)
        zone = gray[y1:y2, x1:x2]

        if prev is not None:
            # [TODO 2] 앞 장과의 차이를 25 로 이진화하고, 달라진 화소 수를 센다
            diff = cv2.absdiff(zone, prev)
            _, mask = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
            count = int((mask > 0).sum())
            ratio = count / mask.size * 100     # 구역 크기가 달라도 비교되게 % 로 바꾼다
            moving = ratio > LIMIT
        prev = zone

        # [TODO 3] 움직임이 있으면 빨간 테두리 + 글자, 없으면 초록 테두리
        if moving:
            total += 1
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
            cv2.putText(frame, "MOTION " + str(count), (x1, max(y1 - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        else:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 0), 2)
    else:
        cv2.putText(frame, "Drag the mouse to set a zone", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

    if dragging:                            # 끄는 동안 노란 상자로 미리 보여 준다
        cv2.rectangle(frame, start, cur, (0, 255, 255), 1)

    cv2.imshow("zone", frame)
    key = cv2.waitKey(30)
    if key == ord("q"):
        break
    elif key == ord("r"):                   # 구역 지우기
        roi, prev = None, None

print("움직임이 잡힌 장면 수:", total)
cap.release()
cv2.destroyAllWindows()