import cv2
import numpy


# TODO 1: 영상을 입력으로 받아 영상의 히스토그램 영상을 리턴하는 함수를 만드세요.
def draw_histogram(img):
    total_pixel = img.shape[0] * img.shape[1]
    histogram = [0 for i in range(256)]
    histogram_img = numpy.ones((total_pixel, 256))

    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            histogram[img[i, j]] += 1
    
    return histogram_img
    

if __name__ == "__main__":
    # 이미지를 읽어옵니다.
    img = cv2.imread("./img/night.jpg", cv2.IMREAD_GRAYSCALE)
    
    # 결과를 확인합니다.
    histogram_img = draw_histogram(img)
    histogram_img = cv2.resize(histogram_img, (256, 256))
    
    cv2.imwrite("out/lab3_result.jpg", histogram_img)
    cv2.imshow("night", img)
    cv2.imshow("histogram", histogram_img / 255)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
