import cv2

xray = cv2.imread(r'C:\cv_lab\xray_chest.jpg', cv2.IMREAD_GRAYSCALE)

eq = cv2.equalizeHist(xray)
clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
local = clahe.apply(xray)

cv2.imshow('raw', xray)
cv2.imshow('eq', eq)
cv2.imshow('clahe', local)
cv2.waitKey(0)
cv2.destroyAllWindows()