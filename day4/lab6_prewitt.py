import numpy as np
import cv2


def prewitt(img):
    # TODO 1: dst_vertical_edge 변수에 수직 프리윗 필터를 적용하세요.
    vertical_edge = np.array(
        [[-1, 0, 1],
        [-1, 0, 1],
        [-1, 0, 1]]
    )
    dst_vertical_edge = cv2.filter2D(img, -1, vertical_edge)
    
    # TODO 2: dst_horizontal_edge 변수에 수평 프리윗 필터를 적용하세요.
    horizontal_edge = np.array(
        [[-1, -1, -1],
        [0, 0, 0],
        [1, 1, 1]]
    )
    dst_horizontal_edge = cv2.filter2D(img, -1, horizontal_edge)
    
    
    # 결과 이미지는 수직/수평 프리윗 필터를 적용시킨 두 이미지의 합을 반환하세요.
    return dst_vertical_edge + dst_horizontal_edge


if __name__ == "__main__":
    # 이미지를 읽어옵니다.
    img = cv2.imread("./img/team.png", cv2.IMREAD_GRAYSCALE)
    
    # 프리윗 피터를 적용한 결과를 확인해봅니다.
    filtered_img = prewitt(img)
    cv2.imwrite("out/lab6_result.jpg", filtered_img)
    cv2.imshow("img", img)
    cv2.imshow("result", filtered_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
