# 실습 A — 기울어진 명판 펴기 ([TODO] 를 채운다)
import os
import cv2
import numpy as np


def flatten(img, corners, width, height):
    """사진(img)에서 네 귀퉁이(corners) 안쪽을 width × height 크기로 편 영상을 돌려준다."""
    # [TODO 1] corners 를 float32 배열 src 로 만든다
    src = np.float32(corners)
    # [TODO 2] 펴진 뒤의 네 귀퉁이 dst 를 만든다 (왼쪽 위부터 시계 방향)
    dst = np.float32([[0, 0], [width, 0], [width, height], [0, height]])
    # [TODO 3] 변환 행렬을 구한다
    M = cv2.getPerspectiveTransform(src, dst)
    # [TODO 4] 사진을 편다
    flat = cv2.warpPerspective(img, M, (width, height))
    return flat


def to_scan(flat):
    """편 영상을 스캔한 문서처럼 흑백 두 값으로 바꾼다."""
    # [TODO 5] 흑백으로 바꾼 뒤 adaptiveThreshold 를 적용한다 (블록 크기 31, C 는 15)
    gray = cv2.cvtColor(flat, cv2.COLOR_BGR2GRAY)
    scan = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                 cv2.THRESH_BINARY, 31, 15)
    return scan


if __name__ == "__main__":
    img = cv2.imread(r"C:\cv_lab\img\plate.jpg")
    # 왼쪽 위 → 오른쪽 위 → 오른쪽 아래 → 왼쪽 아래
    corners = [[150, 110], [520, 62], [585, 330], [95, 400]]

    flat = flatten(img, corners, 600, 380)
    scan = to_scan(flat)
    print(flat.shape, scan.shape, np.unique(scan))

    os.makedirs("out", exist_ok=True)
    cv2.imwrite("out/d5_plate_flat.png", flat)
    cv2.imwrite("out/d5_plate_scan.png", scan)
    cv2.imshow("img", img)
    cv2.imshow("flat", flat)
    cv2.imshow("scan", scan)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
