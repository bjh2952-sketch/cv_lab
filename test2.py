import cv2
from ultralytics import YOLO

P1, P2 = (0, 130), (640, 280)        # 기준선의 양 끝



model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(r"C:\cv_lab\video\person_walking.mp4")

last_side = {}                       # 사람 id → 마지막으로 있던 쪽 (True = 선 아래)
in_ids, out_ids = set(), set()       # 들어온 사람 · 나간 사람의 id


def is_below(cx, cy):
    """점 (cx, cy) 가 기준선 아래에 있으면 True"""
    line_y = P1[1] + (P2[1] - P1[1]) * (cx - P1[0]) / (P2[0] - P1[0])
    return cy > line_y


while True:
    ok, frame = cap.read()
    if not ok:
        break

    # 사람(클래스 0)만, 신뢰도 0.5 이상만 추적한다
    result = model.track(frame, persist=True, classes=[0], conf=0.5, verbose=False)[0]

    crossed = False
    if result.boxes.id is not None:              # 추적된 사람이 없으면 id 가 None 이다
        for box, tid in zip(result.boxes.xyxy, result.boxes.id):
            x1, y1, x2, y2 = map(int, box)
            tid = int(tid)
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            cv2.circle(frame, (cx, cy), 4, (0, 255, 255), -1)

            side = is_below(cx, cy)
            if tid in last_side and side != last_side[tid]:      # 쪽이 바뀌었다 = 선을 넘었다
                (in_ids if side else out_ids).add(tid)           # 위 → 아래는 IN, 아래 → 위는 OUT
                crossed = True
            last_side[tid] = side

    color = (255, 255, 255) if crossed else (255, 0, 255)        # 넘는 순간 선이 희게 깜빡인다
    cv2.line(frame, P1, P2, color, 3)

    frame[0:40, 0:120] = (102, 0, 153)
    frame[0:40, 510:640] = (102, 0, 153)
    cv2.putText(frame, f"IN: {len(in_ids)}", (0, 30), cv2.FONT_HERSHEY_DUPLEX, 1, (255, 255, 255), 1)
    cv2.putText(frame, f"OUT: {len(out_ids)}", (510, 30), cv2.FONT_HERSHEY_DUPLEX, 1, (255, 255, 255), 1)

    cv2.imshow("frame", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()