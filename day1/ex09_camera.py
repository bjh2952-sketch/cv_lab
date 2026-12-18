import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # 0번 카메라
if not cap.isOpened():
    print("카메라를 열지 못했다")
    exit()

while True:
    ok, frame = cap.read()
    if not ok:
        break

    frame = cv2.flip(frame, 1)             # 좌우 뒤집기 (거울처럼)
    cv2.imshow("camera", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
