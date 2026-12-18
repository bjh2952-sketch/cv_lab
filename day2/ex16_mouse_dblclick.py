import cv2

def onMouse(event, x, y, flags, param):
    # 마우스를 더블 클릭한 경우
    if event == cv2.EVENT_LBUTTONDBLCLK:
        center = (x, y)
        radius = 10
        color = param[0]
        img = param[1]
        cv2.circle(img, center, radius, color, 2)

img_color = cv2.imread("./img/lena.jpg", cv2.IMREAD_COLOR)
window_name = "GUI_EXAMPLE"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

# 콜백 함수 등록
param = [(0, 255, 255), img_color]
cv2.setMouseCallback(window_name, onMouse, param)

while True:
    cv2.imshow(window_name, img_color)
    # 활성화된 윈도우 창에서 q를 누르면 창이 꺼지도록 종료
    key_pressed = cv2.waitKey(1)
    if key_pressed == ord("q"):
        break

cv2.destroyAllWindows()
