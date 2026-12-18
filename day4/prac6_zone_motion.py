# 연습 6 · 출입 금지 구역의 움직임 감지
#   CCTV 영상에서 줄을 쳐 둔 구역(왼쪽 위)에 움직임이 생기면 경고한다.
#   방법: 구역을 흑백 · 블러 한 뒤 바로 앞 장과의 차이(absdiff)를 이진화해, 달라진 화소를 센다.
#   기대 결과: 평소에는 구역에 초록 테두리, 누가 지나가면 빨간 테두리와 MOTION 글자가 나온다.
#             영상이 끝나거나 q 를 누르면 「움직임이 잡힌 장면 수」 가 출력된다.
import cv2

cap = cv2.VideoCapture("video/cctv.avi")   # 카메라로 하려면 (0, cv2.CAP_DSHOW)

x, y, w, h = 20, 150, 280, 70   # 출입 금지 구역
LIMIT = 300                     # 달라진 화소가 이보다 많으면 움직임
prev = None                     # 바로 앞 장의 구역
total = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break

    # [TODO 1] frame 을 흑백으로 바꾸고 가우시안 블러 (5, 5) 한 뒤, 구역만 잘라 zone 에 담는다
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5,5), 0)
    zone = gray[y:y+h, x:x+h]

    moving = False
    if prev is not None:
        # [TODO 2] zone 과 prev 의 차이(cv2.absdiff)를 기준 25 로 이진화하고,
        #          0 보다 큰 화소 수 count 를 세어 LIMIT 보다 많으면 moving 을 True 로 한다
        diff = cv2.absdiff(zone, prev)
        _, mask = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
        count = int((mask >0).sum())
        moving = count > LIMIT
    prev = zone

    if moving:
        total += 1
        # [TODO 3] 구역에 빨간 테두리(두께 3)를 그리고, 그 위에 "MOTION " + str(count) 를 적는다
        cv2.rectangle(frame, (x,y), (s+w, y+h), (0,0,255), 3)

    else:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 200, 0), 2)

    cv2.imshow("zone", frame)
    if cv2.waitKey(30) == ord("q"):
        break

print("움직임이 잡힌 장면 수:", total)
cap.release()
cv2.destroyAllWindows()
