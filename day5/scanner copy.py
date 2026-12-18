import os
import cv2
import numpy as np

SOURCE ="img/plate.jpg"
cv2.imread(SOURCE)
cv2.VideoCapture(SOURCE)

W, H = 600, 380
pts = []                             # 내가 찍은 점들

def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
        pts.append([x, y])

cv2.namedWindow("scanner")
cv2.setMouseCallback("scanner", on_mouse)
os.makedirs("out", exist_ok=True)

while True:
    view = img.copy()
    for i, p in enumerate(pts):      # 찍은 점과 번호를 그린다
        cv2.circle(view, p, 8, (0, 255, 255), -1)
        cv2.putText(view, str(i), (p[0] + 10, p[1] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    if len(pts) == 4:                # 네 점이 모이면 편다
        cv2.polylines(view, [np.int32(pts)], True, (0, 255, 255), 2)
        dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
        M = cv2.getPerspectiveTransform(np.float32(pts), dst)
        flat = cv2.warpPerspective(img, M, (W, H))
        cv2.imshow("scan", flat)
    cv2.imshow("scanner", view)

    key = cv2.waitKey(20)
    if key == ord("q"):
        break
    elif key == ord("r"):            # 다시 찍기
        pts.clear()
    elif key == ord("s") and len(pts) == 4:
        cv2.imwrite("out/d5_scan.png", flat)
        print("저장: out/d5_scan.png")

cv2.destroyAllWindows()
