# 연습 2 — 잘리지 않게 돌리는 함수 ([TODO] 를 채운다)
#   부품 사진을 아무 각도로 돌려도 귀퉁이가 잘리지 않는 함수 rotate_full 을 만든다.
#   기대 결과: 터미널에  30 (735, 794, 3) / 45 (791, 791, 3) / 90 (640, 480, 3)
#             r45 창에 45도 돌아간 기판이 잘리지 않고 다 보인다
import cv2


def rotate_full(img, angle):
    # 사진(img)을 angle 도 돌리되, 잘리지 않게 캔버스를 키운 영상을 돌려준다.
    h, w = img.shape[:2]
    # [TODO 1] 사진의 중심을 기준으로 angle 도 돌리는 행렬 M 을 만든다
    M = cv2.getRotationMatrix2D(w / 2, h / 2), angle, 1.0

    cos, sin = abs(M[0, 0]), abs(M[0, 1])
    # [TODO 2] 돌린 뒤의 가로 new_w 와 세로 new_h 를 구한다 (정수로)

    # [TODO 3] 새 캔버스의 가운데로 오도록 M 의 마지막 열에 이동 거리를 더한다

    # [TODO 4] 크기 (new_w, new_h) 로 돌린 영상을 돌려준다


if __name__ == "__main__":
    img = cv2.imread("img/board.jpg")
    for angle in (30, 45, 90):
        print(angle, rotate_full(img, angle).shape)

    cv2.imshow("img", img)
    cv2.imshow("r45", rotate_full(img, 45))
    cv2.waitKey(0)
    cv2.destroyAllWindows()
