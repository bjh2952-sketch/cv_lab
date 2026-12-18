# mycam.py — 나만의 카메라 앱 (3일차: 0 원본, 1 흑백, 2 이진화, 3 색으로 골라내기)
import os
import time
import cv2
import numpy as np

LOWER = np.array([5, 120, 120])       # 3번 모드가 고를 색 (HSV, 주황)
UPPER = np.array([22, 255, 255])

def apply_mode(frame, mode):
    """mode 에 맞게 바꾼 화면을 돌려준다. 결과는 언제나 3채널(BGR)."""
    if mode == 1:                     # 흑백
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    if mode == 2:                     # 이진화 (Otsu)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        t, binary = cv2.threshold(gray, 0, 255,
                                  cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return cv2.cvtColor(binary, cv2.COLOR_GRAY2BGR)
    if mode == 3:                     # 색으로 골라내기
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, LOWER, UPPER)
        return cv2.bitwise_and(frame, frame, mask=mask)
    return frame                      # 0: 원본

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # 카메라가 없으면 "video/cctv.avi"
os.makedirs("out", exist_ok=True)

writer = None                              # 녹화 중이 아니면 None
mode = 0                                   # 지금 모드

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)
    frame = apply_mode(frame, mode)        # 오늘 붙인 한 줄

    if writer is not None:                 # 녹화 중이면 파일에 쓴다
        writer.write(frame)

    view = frame.copy()                    # 표시는 복사본에 그린다
    if writer is not None:
        cv2.circle(view, (30, 30), 12, (0, 0, 255), -1)   # 빨간 점
    cv2.putText(view, "mode " + str(mode), (60, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)

    cv2.imshow("mycam", view)
    key = cv2.waitKey(1)

    if key == ord("q"):
        break
    elif ord("0") <= key <= ord("3"):      # 숫자 키 0 ~ 3: 모드 바꾸기
        mode = key - ord("0")
    elif key == ord("s"):                  # 사진 한 장 저장
        name = time.strftime("out/photo_%H%M%S.png")
        cv2.imwrite(name, frame)
        print("저장:", name)
    elif key == ord("r"):                  # 녹화 시작 / 정지
        if writer is None:
            h, w = frame.shape[:2]
            name = time.strftime("out/video_%H%M%S.mp4")
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(name, fourcc, 30, (w, h))
            print("녹화 시작:", name)
        else:
            writer.release()
            writer = None
            print("녹화 끝")

if writer is not None:
    writer.release()
cap.release()
cv2.destroyAllWindows()
