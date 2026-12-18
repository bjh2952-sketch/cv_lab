import cv2

cap = cv2.VideoCapture("video/cctv.avi")
total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

def nothing(pos):
    pass

cv2.namedWindow("seek")
cv2.createTrackbar("frame", "seek", 0, total - 1, nothing)

while True:
    pos = cv2.getTrackbarPos("frame", "seek")
    cap.set(cv2.CAP_PROP_POS_FRAMES, pos)          # pos 번째 장으로 간다
    ok, frame = cap.read()
    if not ok:
        break

    cv2.putText(frame, f"{pos} / {total - 1}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2, cv2.LINE_AA)
    cv2.imshow("seek", frame)
    if cv2.waitKey(30) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
