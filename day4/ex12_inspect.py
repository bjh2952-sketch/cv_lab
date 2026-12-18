import cv2
import numpy as np

good = cv2.imread("img/board.jpg", cv2.IMREAD_GRAYSCALE)
bad = good.copy()
cv2.line(bad, (300, 200), (420, 262), 230, 2)   # 흠집을 흉내 낸 선

def edge(img):
    return cv2.Canny(cv2.GaussianBlur(img, (5, 5), 0), 50, 150)

diff = cv2.absdiff(edge(good), edge(bad))   # 두 윤곽선 그림의 차이
count = (diff > 0).sum()
print("달라진 윤곽선 화소:", count)
print("판정:", "불량" if count > 100 else "양품")

cv2.imshow("bad", bad)
cv2.imshow("diff", diff)
cv2.waitKey(0)
cv2.destroyAllWindows()
