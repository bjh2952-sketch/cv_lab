import cv2

cap = cv2.VideoCapture("video/cctv.avi")
ok, frame = cap.read()
cap.release()

x, y, w, h = 240, 210, 55, 105   # 가릴 영역 (사람)
roi = frame[y:y+h, x:x+w]
frame[y:y+h, x:x+w] = cv2.GaussianBlur(roi, (31, 31), 0)

cv2.imshow("privacy", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()
