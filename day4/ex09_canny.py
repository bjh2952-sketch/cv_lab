import cv2
import numpy as np

gray = cv2.imread("img/board.jpg", cv2.IMREAD_GRAYSCALE)

blur = cv2.GaussianBlur(gray, (5, 5), 0)  # 먼저 잡음을 줄인다
edges = cv2.Canny(blur, 50, 150)   # 낮은 임곗값, 높은 임곗값

print(edges.shape, edges.dtype, np.unique(edges))

cv2.imshow("gray", gray)
cv2.imshow("edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
