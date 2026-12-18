import os
import cv2

os.makedirs("out", exist_ok=True)
d = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)

for i in [7, 23]:
    marker = cv2.aruco.generateImageMarker(d, i, 200)   # i번, 200 화소
    cv2.imwrite(f"out/marker{i}.png", marker)

print(marker.shape, marker.dtype)
cv2.imshow("marker 23", marker)
cv2.waitKey(0)
cv2.destroyAllWindows()
