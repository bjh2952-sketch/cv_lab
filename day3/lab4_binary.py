import numpy
import cv2

# TODO 1: img를 이진이미지로 만든 뒤, 이진 이미지를 반환하는 함수를 구현하세요.
def binarization(img, threshold):
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            img[i, j] = 255 if img[i, j] >= threshold else 0

    return img


if __name__ == "__main__":
    threshold = 128
    img = cv2.imread("img/team.jpg", cv2.IMREAD_GRAYSCALE)
    
    cv2.imshow("team", img)

    binary_img = binarization(img, threshold)
    
    cv2.imwrite("out/lab4_result.jpg", binary_img)
    cv2.imshow("result", binary_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
