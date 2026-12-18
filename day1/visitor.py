import cv2, os, time
import requests

SOURCE = 0 #"video/cctv.avi"
SERVER = 'http://127.0.0.1:5000/alert'
Y1, Y2, X1, X2 = 200, 480, 200, 500  # 480x640 = > 640x480
LIMIT = 2
N = 5                                    # 몇 장 연속이어야 믿을 것인가, voting

cap = cv2.VideoCapture(SOURCE)
ok, frame = cap.read()
base = cv2.cvtColor(frame[Y1:Y2, X1:X2], cv2.COLOR_BGR2GRAY).astype(int)

os.makedirs("out", exist_ok=True)

def notify(text):
    text = time.strftime("%H:%M:%S") + " " + text
    try:
        r = requests.post(SERVER, json={"text": text}, timeout=10)
        print("알림:", text, r.json())
    except requests.RequestException as e:
        print("알림 실패 (서버가 켜져 있는지 본다):", type(e).__name__)

here = False                             # 지금 사람이 있는가 (방금 전 상태를 기억한다)
over = 0                                 # 연속으로 LIMIT 을 넘은 장수
under = 0                                # 연속으로 LIMIT 아래인 장수
visits = 0
index = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break
    index += 1

    gray = cv2.cvtColor(frame[Y1:Y2, X1:X2], cv2.COLOR_BGR2GRAY).astype(int)
    rate = (abs(gray - base) > 30).mean() * 100

    if rate > LIMIT:
        over += 1
        under = 0
    else:
        under += 1
        over = 0

    if not here and over >= N:
        here = True
        visits += 1
        cv2.imwrite(f"out/in_{visits}.png", frame)
        print(index, "번째 장: 들어옴", visits)
        notify(f"누가 나타났다! ({visits}번째)")
    if here and under >= N:
        here = False
        cv2.imwrite(f"out/out_{visits}.png", frame)
        print(index, "번째 장: 나감")
        notify("나갔다")

    color = (0, 0, 255) if here else (0, 255, 0)
    cv2.rectangle(frame, (X1, Y1), (X2, Y2), color, 3)
    cv2.imshow("guard", frame)
    key = cv2.waitKey(30)
    if key == ord("q"):
        break
    if key == ord("b"):
        base = gray

cap.release()
cv2.destroyAllWindows()
print("다녀간 횟수:", visits)