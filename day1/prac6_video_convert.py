# 연습 6 · 영상 변환기: 흑백 · 절반 크기 · 2배속
#   CCTV 영상을 흑백으로, 가로 세로 절반으로, 두 장 중 한 장만 골라 out/p6_small.mp4 로 저장한다.
#   기대 결과: 795장 → 398장, 크기 384 x 288. 같은 속도(초당 10장)로 저장하므로 재생하면 2배 빠르다
import cv2, os

cap = cv2.VideoCapture("video/cctv.avi")
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) // 2
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) // 2
fps = cap.get(cv2.CAP_PROP_FPS)

os.makedirs("out", exist_ok=True)
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
writer = cv2.VideoWriter("out/cctv_small_gray.mp4", fourcc, fps, (w, h))   # [TODO] 저장할 파일을 연다 (크기는 (w, h))

index = 0
count = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break

    if index % 2 == 0:                                 # 두 장 중 한 장만
        small = cv2.resize(frame, (w, h))   # [TODO] 가로 세로를 절반으로 줄인다 (두 칸마다 한 점)
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)   # [TODO] 흑백으로 바꾼다
        out = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)   # 저장하려면 다시 3채널로
        writer.write(out)   # [TODO] 파일에 한 장 쓴다
        count += 1
        cv2.imshow("convert", out)
        if cv2.waitKey(1) == ord("q"):
            break
    index += 1

cap.release()
writer.release()
cv2.destroyAllWindows()
print("읽은 장수", index, "· 저장한 장수", count, "· 크기", w, "x", h)
