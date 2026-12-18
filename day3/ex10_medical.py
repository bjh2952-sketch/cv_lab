import cv2

# 흉부 엑스레이
xray = cv2.imread(r"C:\cv_lab\xray_chest.jpg", cv2.IMREAD_GRAYSCALE)

eq = cv2.equalizeHist(xray)       # 사진 전체를 한 번에
clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
local = clahe.apply(xray)         # 구역마다 따로

print("표준편차:", round(xray.std()), round(eq.std()), round(local.std()))

cv2.imshow("xray", xray)
cv2.imshow("equalizeHist", eq)
cv2.imshow("CLAHE", local)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 현미경으로 본 혈액
blood = cv2.imread("img/blood.jpg", cv2.IMREAD_GRAYSCALE)

# 세포가 배경보다 어둡다 → INV 로 뒤집어 세포를 흰색으로
t, cells = cv2.threshold(blood, 0, 255,
                         cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

ratio = cv2.countNonZero(cells) / cells.size * 100
print("Otsu 가 고른 임곗값:", t)
print("세포가 차지하는 넓이:", round(ratio, 1), "%")

cv2.imshow("blood", blood)
cv2.imshow("cells", cells)
cv2.waitKey(0)
cv2.destroyAllWindows()
