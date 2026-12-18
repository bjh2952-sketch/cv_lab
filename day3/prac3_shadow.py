# 연습 3 · 그늘진 구역 살리기
#   왼쪽 절반에 건물 그늘이 진 CCTV 장면이다. 전체 평활화와 CLAHE 중
#   어느 쪽이 그늘과 양지의 밝기 차이를 줄이는지 숫자로 확인한다.
#   기대 결과: 차이가 원본 102 → 전체 평활화 123(더 벌어진다) → CLAHE 72
import cv2

def gap(name, gray):
    # [TODO 1] 왼쪽 300열(그늘)과 오른쪽 300열(양지)의 평균 밝기
    left = gray[:, :300].mean()
    right = gray[:, -300].mean()
    print(name, "그늘", round(left), "양지", round(right),
          "차이", round(right - left))

img = cv2.imread("img/yard_shadow.jpg", cv2.IMREAD_GRAYSCALE)

# [TODO 2] 사진 전체를 한 번에 평활화한다
whole = cv2.equalizeHist(img)

# [TODO 3] CLAHE (clipLimit 4.0, 구역 8 × 8) 를 만들어 적용한다
clahe = cv2.createCLAHE(clipLimit=4.0,  tileGridSize=(8, 8))
local = clahe.apply(img)

gap("원본       ", img)
gap("전체 평활화", whole)
gap("CLAHE      ", local)

cv2.imshow("shadow", img)
cv2.imshow("equalizeHist", whole)
cv2.imshow("CLAHE", local)
cv2.waitKey(0)
cv2.destroyAllWindows()
