# 연습 4 · 조명 불량 사진 골라내기
#   현장 사진의 평균 밝기가 60 보다 낮으면 「조명 불량」, 아니면 「정상」 으로 판정하고 불량 장수를 센다.
#   기대 결과: yard_dark.jpg 와 night.jpg 가 조명 불량, 불량 2장
import cv2

names = ["yard.jpg", "yard_dark.jpg", "plate.jpg", "night.jpg", "board.jpg"]
LIMIT = 60
bad = 0

for name in names:
    gray = cv2.imread(fr'C:\cv_lab\img\{name}', cv2.IMREAD_GRAYSCALE)   # [TODO] 사진을 흑백으로 읽는다
    mean = gray.mean()   # [TODO] 평균 밝기를 구한다
    if mean < LIMIT:   # [TODO] 평균 밝기가 LIMIT 보다 낮은지 검사한다
        result = "조명 불량"
        bad += 1
    else:
        result = "정상"
    print(f"{name:14} 평균 밝기 {mean:6.1f}  {result}")

print("불량", bad, "장 / 전체", len(names), "장")
