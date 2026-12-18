import cv2, os

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

os.makedirs("out", exist_ok=True)
fourcc = cv2.VideoWriter_fourcc(*"mp4v")   # 압축 방식 (mp4)
writer = cv2.VideoWriter("out/rec.mp4", fourcc, 30, (w, h))

count = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break

    writer.write(frame)        # 한 장씩 파일에 쓴다
    count += 1
    cv2.imshow("recording", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
writer.release()               # 닫아야 파일이 완성된다
cv2.destroyAllWindows()
print(count, "장 저장")
