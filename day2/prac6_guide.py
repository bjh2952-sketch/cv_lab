# 연습 6 — 검사 영역 안내 상자
#   영상 한가운데에 검사 영역 상자를 그리고, 상자 밖은 어둡게 한다.
#   트랙바 size 로 상자의 크기(%)를, dark 로 바깥의 어둡기(%)를 바꾼다.
#   s 상자 안만 사진으로 저장 · q 끝내기
#   기대 결과: 가운데만 밝고 바깥은 어두운 화면, 상자 위에 "384 x 288" 처럼 크기
import cv2
import numpy as np

cap = cv2.VideoCapture("video/cctv.avi")   # 카메라로 하려면 (0, cv2.CAP_DSHOW)


def nothing(pos):
    pass


cv2.namedWindow("guide")
# TODO 1: 트랙바 두 개를 만든다. size: 처음 50, 최대 100 · dark: 처음 60, 최대 100

while True:
    ok, frame = cap.read()
    if not ok:
        break
    h, w = frame.shape[:2]

    # TODO 2: 트랙바의 값을 읽는다. size 는 10 보다 작아지지 않게 막는다.
    size = max(cv2.getTrackbarPos('size', 'guide'), 10)
    dark = cv2.getTrackbarPos('dark', 'guide')

    # TODO 3: 상자의 크기 (bw, bh) 와 한가운데에 오도록 하는 두 꼭짓점을 구한다.
    bw, bh = w, h
    x1, y1 = 0, 0
    x2, y2 = w, h

    # TODO 4: frame 과 검은 그림을 섞어 어두운 view 를 만들고, 상자 안만 frame 으로 되돌린다.
    view = frame.copy()

    # TODO 5: 노란 상자를 그리고, 상자 바로 위에 "너비 x 높이" 를 쓴다.

    cv2.imshow("guide", view)
    key = cv2.waitKey(30)
    if key == ord("q"):
        break
    elif key == ord("s"):
        cv2.imwrite("out/prac6_roi.png", frame[y1:y2, x1:x2])
        print("저장: out/prac6_roi.png", (bw, bh))

cap.release()
cv2.destroyAllWindows()
