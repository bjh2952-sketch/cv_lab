import cv2
import numpy as np

print("OpenCV", cv2.__version__)
print("NumPy ", np.__version__)

img = cv2.imread("img/board.jpg")      # 사진 파일 → 숫자 배열

print(type(img))
print(img.shape)                       # (세로, 가로, 채널)
print(img.dtype)                       # 한 칸은 0 ~ 255

cv2.imshow("board", img)     # "board" 창에 그린다
cv2.waitKey(0)               # 키를 누를 때까지 기다린다
cv2.destroyAllWindows()      # 창을 모두 닫는다

gray = cv2.imread("img/board.jpg", cv2.IMREAD_GRAYSCALE)   # 흑백으로 읽기

print(gray.shape)                      # 채널 축이 없다
cv2.imshow("color", img)
cv2.imshow("gray", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()

img2 = cv2.imread("img/bord.jpg")   # 이름이 틀렸다
print(img2)                         # 오류가 아니라 None

img2 = cv2.imread("img/bord.jpg")
if img2 is None:
    print("사진을 읽지 못했다. 파일 이름과 폴더를 확인한다.")

print(img[0, 0])                       # 맨 왼쪽 위 점: [파랑 초록 빨강]
print(img[100, 200])                   # 100번 행, 200번 열
b, g, r = img[100, 200]
print("B =", b, " G =", g, " R =", r)
print(gray[100, 200])                  # 흑백은 숫자 하나
