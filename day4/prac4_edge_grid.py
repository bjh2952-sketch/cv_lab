# 연습 4 · 작업대의 어느 칸에 물건이 있는가
#   작업대 사진을 4 × 4 칸으로 나누고, 칸마다 윤곽선(Canny) 화소를 센다.
#   아무것도 없는 칸은 윤곽선이 거의 없고, 물건이 놓인 칸은 많다.
#   기대 결과: 칸마다 센 수가 네 줄로 출력되고 「물건이 있는 칸: 9 / 16」 이 나온다.
#             grid 창에는 물건이 있는 칸에만 초록 테두리와 화소 수가 그려진다.
import cv2

img = cv2.imread("img/stuff.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# [TODO 1] gray 를 가우시안 블러 (5, 5) 한 뒤 Canny(50, 150) 로 윤곽선을 구한다
edges = None

ROWS, COLS = 4, 4
ch, cw = img.shape[0] // ROWS, img.shape[1] // COLS   # 칸의 높이와 너비
LIMIT = 50   # 윤곽선 화소가 이보다 많으면 물건이 있다

full = 0
for r in range(ROWS):
    counts = []
    for c in range(COLS):
        x, y = c * cw, r * ch
        p1, p2 = (x + 3, y + 3), (x + cw - 3, y + ch - 3)   # 칸의 두 모서리
        # [TODO 2] edges 에서 이 칸(y ~ y + ch, x ~ x + cw)을 잘라, 0 보다 큰 화소의 수를 센다
        count = 0
        counts.append(count)
        if count > LIMIT:
            full += 1
            # [TODO 3] img 의 이 칸(p1 ~ p2)에 초록 테두리(두께 3)를 그리고, 왼쪽 위에 count 를 적는다
        else:
            cv2.rectangle(img, p1, p2, (160, 160, 160), 1)
    print(counts)
print("물건이 있는 칸:", full, "/", ROWS * COLS)

cv2.imwrite("out/prac4_result.png", img)
cv2.imshow("edges", edges)
cv2.imshow("grid", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
