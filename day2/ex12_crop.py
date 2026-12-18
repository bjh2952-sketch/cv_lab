import cv2

img_color = cv2.imread("img/board.jpg")

# 이미지 크롭하기
img_croped = img_color[0:img_color.shape[0] // 2, :]
print("이미지를 횡으로 크롭하기: ", type(img_croped), img_croped.shape)

chip = img_color[375:475, 345:495]           # [시작 행:종료 행, 시작 열:종료 열]
print("칩 영역:", chip.shape)

cv2.imshow("croped", img_croped)
cv2.imshow("chip", chip)
cv2.waitKey(0)
cv2.destroyAllWindows()
