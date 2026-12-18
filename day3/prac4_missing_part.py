# 연습 4 · 부품이 빠진 줄 찾기
#   트레이에 부품이 네 줄로 놓여 있다 (img/tray.png). 이진화한 뒤
#   줄마다 흰 화소 수를 세어, 부품이 빠진 줄에 빨간 상자를 그린다.
#   기대 결과: 「부품이 빠진 줄: 3 번째」, 셋째 줄에 빨간 상자와 MISSING
import cv2

img = cv2.imread("img/tray.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# [TODO 1] Otsu 로 이진화한다 (부품이 흰색)
binary = cv2.threshold(gray, 0, 255, 
                       cv2.THRESH_BINARY + cv2.THRESH_OTSU)

h, w = binary.shape
step = h // 4                         # 한 줄의 높이
counts = []
for i in range(4):
    # [TODO 2] i 번째 줄을 잘라(ROI) 흰 화소 수를 센다
    row = binary[i * step:(i + 1) * step, :]
    counts.append(cv2.countNonZero(row))
print("줄마다 흰 화소 수:", counts)

# [TODO 3] 흰 화소가 가장 적은 줄의 번호 (0 부터)
worst = counts.index(min(counts))
print("부품이 빠진 줄:", worst + 1, "번째")

y = worst * step
cv2.rectangle(img, (0, y), (w - 1, y + step), (0, 0, 255), 3)
cv2.putText(img, "MISSING", (8, y + 28),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

cv2.imshow("tray", img)
cv2.imshow("binary", binary)
cv2.waitKey(0)
cv2.destroyAllWindows()
