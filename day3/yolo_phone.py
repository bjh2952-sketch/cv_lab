import cv2
from ultralytics import YOLO
from phonecam import PhoneCam

yolo = YOLO("yolo26n.pt")     # 모델 로드
cap = PhoneCam()              # 터미널에 나온 주소를 폰 브라우저로 연다

while True:
    ok, frame = cap.read()
    if not ok:
        print("폰이 접속하지 않았습니다")
        break

    result = yolo(frame, classes=0, verbose=False)[0]   # 0 = 사람

    cv2.imshow("yolo phone", result.plot())
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()