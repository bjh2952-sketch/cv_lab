import cv2

img_color = cv2.imread("img/board.jpg")
print("원본:", img_color.shape)

# 이미지 리사이징하기
img_resized = cv2.resize(img_color, (512, 512))
print("이미지를 512 x 512로 크기 변환: ", type(img_resized), img_resized.shape)

cv2.imshow("original", img_color)
cv2.imshow("resized", img_resized)
cv2.waitKey(0)
cv2.destroyAllWindows()

half = cv2.resize(img_color, None, fx=0.5, fy=0.5)     # 배율로: 가로 · 세로 절반
print("절반:", half.shape)

h, w = img_color.shape[:2]
new_w = 320
new_h = new_w * h // w                                 # 비율을 지킨 세로
keep = cv2.resize(img_color, (new_w, new_h))
print("가로 320 에 맞춤:", keep.shape)
