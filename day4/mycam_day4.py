# mycam.py — 나만의 카메라 앱 (4일차: 4 블러 · 5 윤곽선 · 6 나만의 필터 · 0 원본)
import os
import time
import cv2
import numpy as np

MY_KERNEL = np.array([[-2, -1, 0],
                      [-1,  1, 1],
                      [ 0,  1, 2]])   # 6번: 나만의 필터 (엠보싱)

def apply_mode(frame, mode):
    """mode 에 맞게 처리한 화면을 돌려준다. 결과는 항상 3채널이다."""
    if mode == "4":   # 블러
        return cv2.GaussianBlur(frame, (15, 15), 0)
    if mode == "5":   # 윤곽선
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blur, 50, 150)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    if mode == "6":   # 나만의 필터
        return cv2.filter2D(frame, -1, MY_KERNEL)
    return frame   # 0: 원본

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # 카메라가 없으면 "video/cctv.avi"
os.makedirs("out", exist_ok=True)

writer = None   # 녹화 중이 아니면 None
mode = "0"

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)

    result = apply_mode(frame, mode)   # 오늘 붙인 한 줄

    if writer is not None:   # 처리한 화면을 녹화한다
        writer.write(result)

    view = result.copy()
    cv2.putText(view, "mode " + mode, (10, 470),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    if writer is not None:
        cv2.circle(view, (30, 30), 12, (0, 0, 255), -1)

    cv2.imshow("mycam", view)
    key = cv2.waitKey(1)

    if key == ord("q"):
        break
    elif key in (ord("0"), ord("4"), ord("5"), ord("6")):
        mode = chr(key)   # 누른 숫자가 곧 모드
    elif key == ord("s"):   # 사진 한 장 저장
        name = time.strftime("out/photo_%H%M%S.png")
        cv2.imwrite(name, result)
        print("저장:", name)
    elif key == ord("r"):   # 녹화 시작 / 정지
        if writer is None:
            h, w = result.shape[:2]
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
