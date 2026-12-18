# 추가 실습 A — 검사 결과 표시하기
import cv2

# 검사기가 넘겨준 결과: (부품 이름, (x, y, w, h), 정상인가)
results = [
    ("IC1", (345, 375, 150, 100), True),
    ("C12", (30, 190, 80, 100), False),
    ("U3", (175, 95, 75, 55), True),
    ("Q7", (60, 330, 70, 70), False),
]

GREEN, RED, WHITE = (0, 200, 0), (0, 0, 255), (255, 255, 255)
FONT = cv2.FONT_HERSHEY_SIMPLEX


def draw_result(img, name, box, ok):
    x, y, w, h = box
    # TODO 1: 정상이면 초록, 불량이면 빨강을 고른다.
    color = GREEN if ok else RED
    # TODO 2: 영역에 두께 3의 사각형을 그린다. (오른쪽 아래 = (x + w, y + h))
    cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)

    # TODO 3: 사각형 바로 위에 높이 26의 속을 채운 이름표 바탕을 그린다.
    cv2.rectangle(img, (x, y - 26), (x + w, y), color, -1)
    # TODO 4: 이름표에 "이름 OK" 또는 "이름 NG" 를 흰 글씨로 쓴다.
    text = name + (" ok" if ok else " ng")
    cv2.putText(img, text, (x + 4, y - 6), FONT, 0.6, WHITE, cv2.LINE_AA)

if __name__ == "__main__":
    img = cv2.imread("img/board.jpg")

    for name, box, ok in results:
        draw_result(img, name, box, ok)

    # TODO 5: 불량 개수를 세어 왼쪽 위에 "NG: 2 / 4" 처럼 쓴다.
    ng = sum(1 for name, box, ok in results if not ok)
    cv2.rectangle(img, (0,0), (190, 40), (0,0,0), -1)
    cv2.putText(img, f'Ng: {ng} / {len(results)}', (10, 29), FONT, 0.9, WHITE, 2, cv2.LINE_AA)
    cv2.imwrite("out/lab_a_mark.png", img)
    cv2.imshow("result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
