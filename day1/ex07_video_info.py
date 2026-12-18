import cv2

cap = cv2.VideoCapture("video/cctv.avi")   # 영상 파일을 연다

print(cap.isOpened())
print("가로  :", cap.get(cv2.CAP_PROP_FRAME_WIDTH))
print("세로  :", cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print("초당  :", cap.get(cv2.CAP_PROP_FPS), "장")
print("전체  :", cap.get(cv2.CAP_PROP_FRAME_COUNT), "장")

ok, frame = cap.read()                     # 한 장 꺼낸다
print(ok, frame.shape, frame.dtype)        # 한 장은 사진(배열)이다
cap.release()
