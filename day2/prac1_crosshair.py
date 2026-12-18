# 연습 1 — 검사 카메라의 조준선
#   사진 한가운데에 십자선과 원을 그리고, 사진 크기와 중심 좌표를 적는다.
#   기대 결과: 노란 십자선 · 원 세 개 · 빨간 중심점 · "640 x 480  center (320, 240)"
import cv2

img = cv2.imread("img/board.jpg")
YELLOW, RED, WHITE = (0, 255, 255), (0, 0, 255), (255, 255, 255)

# TODO 1: 사진의 높이 h, 너비 w 와 중심 (cx, cy) 를 구한다.
h, w = img.shape[:2]
cx, cy = w // 2, h // 2

# TODO 2: 중심을 지나는 가로선과 세로선을 노란색, 두께 1 로 긋는다.
cv2.line(img, (0, cy), (w - 1, cy), YELLOW, 1)
cv2.line(img, (cx, 0), (cx, h - 1), YELLOW, 1)

# TODO 3: 중심에 반지름 50, 100, 150 의 노란 원을 그린다. (for 문)
for r in (50, 100, 150):
    cv2.circle(img, (cx, cy), r, YELLOW, 1, cv2.LINE_AA)

# TODO 4: 중심에 반지름 4 의 속을 채운 빨간 점을 찍는다.
cv2.circle(img, (cx, cy), 4, RED, -1)
# TODO 5: 왼쪽 위에 검은 바탕(0, 0) ~ (370, 36) 을 깔고 흰 글씨로 크기와 중심을 쓴다.
cv2.rectangle(img, (0, 0), (378, 36), (0, 0, 0), -1)
cv2.putText(img, f'{w} x {h} center ({cx}, {cy})', (8, 25),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, WHITE, 2, cv2.LINE_AA)


cv2.imwrite("out/prac1_crosshair.png", img)
cv2.imshow("crosshair", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
