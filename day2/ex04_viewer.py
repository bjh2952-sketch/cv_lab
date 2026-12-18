import cv2

files = ["img/board.jpg", "img/coins.png", "img/fruits.jpg"]
idx = 0

while True:
    img = cv2.imread(files[idx])
    cv2.imshow("viewer", img)
    cv2.setWindowTitle("viewer", files[idx])

    key = cv2.waitKey(0)
    if key == ord("q") or key == 27:
        break
    elif key == ord("n"):                  # next: 다음 사진
        idx = (idx + 1) % len(files)
    elif key == ord("p"):                  # prev: 이전 사진
        idx = (idx - 1) % len(files)

cv2.destroyAllWindows()
