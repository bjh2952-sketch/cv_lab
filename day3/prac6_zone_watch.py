# 연습 6 · 출입 금지 구역 감시
#   CCTV 영상에서 구역(초록 상자) 안에 무엇인가 들어오면 상자를 빨갛게
#   바꾸고 WARNING 을 쓴다. 첫 장면을 기준으로 삼아, 지금 장면이 기준과
#   얼마나 달라졌는지를 이진화해서 센다.
#   기대 결과: 사람이 구역을 지날 때만 빨간 상자와 WARNING. q 로 끝낸다.
import cv2

cap = cv2.VideoCapture("video/cctv.avi")   # 카메라: (0, cv2.CAP_DSHOW)
x1, y1, x2, y2 = 330, 230, 480, 380        # 감시 구역
LIMIT = 300                                # 달라진 화소가 이보다 많으면 경고

ok, first = cap.read()
base = cv2.cvtColor(first, cv2.COLOR_BGR2GRAY)     # 기준 장면 (흑백)

while True:
    ok, frame = cap.read()
    if not ok:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    diff = cv2.absdiff(gray, base)         # 두 장면의 차이 (큰 값 - 작은 값)

    # [TODO 1] 차이가 40 보다 큰 화소만 255 로 (이진화)
    moved = None

    # [TODO 2] 구역만 잘라(ROI) 흰 화소 수를 센다
    zone = None
    count = 0

    # [TODO 3] count 가 LIMIT 을 넘으면 빨강, 아니면 초록
    color = (0, 255, 0)

    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)
    cv2.putText(frame, str(count), (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
    if count > LIMIT:
        cv2.putText(frame, "WARNING", (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)

    cv2.imshow("monitor", frame)
    cv2.imshow("moved", moved)
    if cv2.waitKey(30) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
