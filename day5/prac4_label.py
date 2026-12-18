# 연습 4 — 사진 속 명판에 합격 라벨 붙이기 ([TODO] 를 채운다)
#   지금까지는 비스듬한 사진을 정면으로 폈다. 이번에는 거꾸로, 정면에서 그린 라벨을 사진 속 명판의 기울기에 맞춰 붙인다.
#   기대 결과: layer 창은 검은 바탕의 초록 PASS 라벨(정면), result 창은 명판 오른쪽에 라벨이 명판과 같이 기울어져 붙은 사진
#             터미널에 (480, 640, 3) 과 0 보다 큰 화소 수
import cv2
import numpy as np

img = cv2.imread("img/plate.jpg")
h, w = img.shape[:2] #사진 크기
# 사진 속 명판의 네 귀퉁이: 왼쪽 위 → 오른쪽 위 → 오른쪽 아래 → 왼쪽 아래
corners = np.float32([[150, 110], [520, 62], [585, 330], [95, 400]])
W, H = 600, 380                      # 명판을 정면에서 본 크기

# 정면에서 본 명판과 같은 크기의 검은 그림에 라벨을 그린다 (여기는 그대로 둔다)
layer = np.zeros((H, W, 3), np.uint8)
cv2.rectangle(layer, (400, 208), (575, 264), (0, 160, 0), -1)
cv2.putText(layer, "PASS", (422, 252), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (255, 255, 255), 4)

# [TODO 1] 정면의 네 귀퉁이 front 를 만든다 (corners 와 같은 순서)
front = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
# [TODO 2] 정면 → 사진 방향의 변환 행렬 M 을 구한다 (펼 때와 순서가 반대다)
M = cv2.getPerspectiveTransform(front, corners)
# [TODO 3] layer 를 사진과 같은 크기 (w, h) 로 변환해 warped 를 만든다
warsped = cv2.warpPerspective(layer, M, (w, h))
# [TODO 4] warped 에서 검지 않은 화소만 골라(mask) 사진의 복사본 result 에 덮어쓴다
mask = warsped.max(axis=2) > 0
result = img.copy()
result[mask] = warsped[mask]

print(result.shape, int(mask.sum()))
cv2.imshow("layer", layer)
cv2.imshow("result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
