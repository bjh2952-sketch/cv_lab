# 연습 5 · 색으로 부품 분류하기
#   컨베이어 위의 부품(사탕 사진)을 색별로 나눠 화소 수를 세고,
#   가장 많은 색을 출력한다. 빨강은 H 범위가 둘이다.
#   기대 결과: 색마다 그 색 부품만 남은 창 네 개, 「가장 많은 색: red」
import cv2

img = cv2.imread("img/smarties.png")

# [TODO 1] HSV 로 바꾼다
hsv = None

# 색 이름: (H 최소, H 최대).  S 는 120 이상, V 는 100 이상만 고른다
ranges = {"orange": (6, 20), "green": (55, 80), "blue": (95, 130)}

masks = {}
for name, (h1, h2) in ranges.items():
    # [TODO 2] H 가 h1 ~ h2 인 곳의 마스크를 만든다
    masks[name] = None

# [TODO 3] 빨강: H 0 ~ 5 와 170 ~ 179 두 마스크를 합친다
red_a = None
red_b = None
masks["red"] = None

counts = {}
for name, mask in masks.items():
    # [TODO 4] 마스크의 흰 화소 수를 세고, 그 색만 남긴 그림을 띄운다
    counts[name] = 0
    print(name, counts[name])

print("가장 많은 색:", max(counts, key=counts.get))

cv2.waitKey(0)
cv2.destroyAllWindows()
