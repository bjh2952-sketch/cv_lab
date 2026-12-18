import cv2

img = cv2.imread("C:\cv_lab\img\chelsea.png", cv2.IMREAD_GRAYSCALE)

def nothing(pos):                      # 트랙바가 움직일 때 불리는 함수 (할 일 없음)
    pass

cv2.namedWindow("digital")
cv2.createTrackbar("step", "digital", 1, 32, nothing)      # 표본화 간격
cv2.createTrackbar("bits", "digital", 8, 8, nothing)       # 양자화 비트 수

while True:
    step = max(1, cv2.getTrackbarPos("step", "digital"))
    bits = max(1, cv2.getTrackbarPos("bits", "digital"))

    small = img[::step, ::step]                            # 표본화: 점을 띄엄띄엄
    gap = 256 // (2 ** bits)                               # 양자화: 밝기 단계를 줄인다
    small = small // gap * gap
    view = cv2.resize(small, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_NEAREST)

    cv2.imshow("digital", view)
    if cv2.waitKey(30) == ord("q"):
        break

cv2.destroyAllWindows()
