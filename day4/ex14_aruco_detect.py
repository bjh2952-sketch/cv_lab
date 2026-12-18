import cv2

img = cv2.imread("img/aruco_scene.png")

d = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
detector = cv2.aruco.ArucoDetector(d, cv2.aruco.DetectorParameters())

corners, ids, rejected = detector.detectMarkers(img)
print("찾은 마커 번호:", ids.ravel())
print("첫 마커의 네 꼭짓점:")
print(corners[0][0])

cv2.aruco.drawDetectedMarkers(img, corners, ids)
cv2.imshow("aruco", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
