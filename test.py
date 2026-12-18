import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import sys; sys.path.append(".")
from phonecam import PhoneCam

# 이미지 읽기
img_path = "./img/lena.jpg"
img_color = cv2.imread(img_path, cv2.IMREAD_COLOR)

window_name = "GUI_EXAMPLE"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

# 윈도우 생성
cv2.imshow(window_name, img_color)
cv2.waitKey(0)
cv2.destroyAllWindows()



#cv2.imshow('img', gray)
#cv2.waitKey(0)
#cv2.destroyAllWindows()