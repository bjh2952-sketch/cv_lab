import cv2
import numpy as np

img = cv2.imread("img/sudoku.png")
src = np.float32([[56, 65], [368, 52], [389, 390], [28, 387]])
W, H = 450, 450
dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
M = cv2.getPerspectiveTransform(src, dst)
flat = cv2.warpPerspective(img, M, (W, H))

gray = cv2.cvtColor(flat, cv2.COLOR_BGR2GRAY)
scan = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                             cv2.THRESH_BINARY, 21, 10)

cv2.imshow("img", img)
cv2.imshow("flat", flat)
cv2.imshow("scan", scan)
cv2.waitKey(0)
cv2.destroyAllWindows()
