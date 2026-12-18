# 연습 4 — 제조 번호 가리기 (모자이크)
#   명판 사진을 밖으로 보내기 전에 제조 번호를 모자이크로 가린다.
#   방법: 그 영역만 잘라 아주 작게 줄였다가, 점을 그대로 키워 제자리에 붙인다.
#   기대 결과: before 창은 원본, after 창은 제조 번호만 네모 점으로 뭉개진 사진
import cv2


def mosaic(img, box, n):
    """img 의 box (x, y, w, h) 영역을 n 화소 크기의 네모 점으로 뭉갠다."""
    x, y, w, h = box
    # TODO 1: box 영역을 잘라 roi 에 담는다.
    roi = img[y:y+h, x:x+w]
    # TODO 2: roi 를 가로 w // n, 세로 h // n 크기로 줄인다. (INTER_AREA)
    small = cv2.resize(roi, (w // n, h // n), interpolation=cv2.INTER_AREA)
    # TODO 3: small 을 다시 (w, h) 로 키운다. 점이 네모로 보이는 보간법을 고른다.
    big = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
    # TODO 4: 키운 것을 img 의 제자리에 붙인다.
    img[y:y+h, x:x+w] = big


img = cv2.imread("img/plate.jpg")
box = (275, 258, 140, 48)          # 제조 번호가 있는 곳 (x, y, w, h)

# TODO 5: 원본은 그대로 두고, 복사본 out 에만 모자이크(n = 10)를 건다.
out = img.copy()
mosaic(out, box, 10)

cv2.imwrite("out/prac4_mosaic.png", out)
cv2.imshow("before", img)
cv2.imshow("after", out)
cv2.waitKey(0)
cv2.destroyAllWindows()
