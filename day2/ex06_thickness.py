import cv2
import numpy as np

canvas = np.full((240, 640, 3), 255, np.uint8)     # 흰 바탕

cv2.rectangle(canvas, (30, 40), (170, 200), (0, 0, 255), 2)     # 두께 2
cv2.rectangle(canvas, (200, 40), (340, 200), (0, 0, 255), 8)    # 두께 8
cv2.rectangle(canvas, (370, 40), (510, 200), (0, 0, 255), -1)   # -1 = 속을 채운다
cv2.circle(canvas, (575, 120), 50, (0, 160, 0), -1)

cv2.imshow("thickness", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
