import cv2
import numpy as np

img = cv2.imread("img/plate.jpg")

# 명판의 네 귀퉁이: 왼쪽 위 → 오른쪽 위 → 오른쪽 아래 → 왼쪽 아래
src = np.float32([[150, 110], [520, 62], [585, 330], [95, 400]])
W, H = 600, 380                  # 펴서 만들 크기
dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])

M = cv2.getPerspectiveTransform(src, dst)
print(M.shape)
flat = cv2.warpPerspective(img, M, (W, H))

cv2.imshow("img", img)
cv2.imshow("flat", flat)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 같은 네 점인데 순서만 다르게 넣었다 (1번과 3번을 바꿈)
bad = np.float32([[150, 110], [95, 400], [585, 330], [520, 62]])
M2 = cv2.getPerspectiveTransform(bad, dst)
wrong = cv2.warpPerspective(img, M2, (W, H))

cv2.imshow("flat", flat)
cv2.imshow("wrong", wrong)
cv2.waitKey(0)
cv2.destroyAllWindows()

def order_points(pts):
    pts = np.float32(pts)
    s = pts.sum(axis=1)              # x + y
    d = pts[:, 1] - pts[:, 0]        # y - x
    return np.float32([pts[s.argmin()],    # 왼쪽 위: x + y 가 가장 작다
                       pts[d.argmin()],    # 오른쪽 위: y - x 가 가장 작다
                       pts[s.argmax()],    # 오른쪽 아래: x + y 가 가장 크다
                       pts[d.argmax()]])   # 왼쪽 아래: y - x 가 가장 크다

print(order_points(bad))
