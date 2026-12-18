import cv2

# 이미지 읽기
img_path = "./img/lena.jpg"
img_color = cv2.imread(img_path, cv2.IMREAD_COLOR)

# 윈도우 생성
window_name = "GUI_EXAMPLE"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

cv2.imshow(window_name, img_color)
cv2.waitKey(0)
cv2.destroyAllWindows()

board = cv2.imread("img/board.jpg")

cv2.namedWindow("left", cv2.WINDOW_NORMAL)    # 크기를 바꿀 수 있는 창
cv2.namedWindow("right", cv2.WINDOW_NORMAL)
cv2.resizeWindow("left", 480, 360)            # 창 크기 (가로, 세로)
cv2.resizeWindow("right", 480, 360)
cv2.moveWindow("left", 50, 100)               # 창 위치 (화면의 x, y)
cv2.moveWindow("right", 550, 100)

cv2.imshow("left", board)
cv2.imshow("right", cv2.flip(board, 1))
cv2.waitKey(0)
cv2.destroyWindow("left")                     # 창 하나만 닫기
cv2.destroyAllWindows()
