import cv2

cap = cv2.VideoCapture("video/cctv.avi")

while True:
    ok, frame = cap.read()             # 다음 장을 꺼낸다
    if not ok:                         # 더 없으면 끝
        break

    cv2.imshow("video", frame)
    if cv2.waitKey(30) == ord("q"):    # 30ms 기다리며 q 를 누르면 끝
        break

cap.release()
cv2.destroyAllWindows()
