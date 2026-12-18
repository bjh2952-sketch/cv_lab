# 연습 1 · 검사 사진 목록표
#   img 폴더의 사진 다섯 장을 차례로 읽어 이름 · 가로 · 세로 · 채널 수 · 평균 밝기를 한 줄씩 출력한다.
#   기대 결과: board.jpg 는 640 x 480, 채널 3, 평균 밝기 약 104
import cv2

names = ["board.jpg", "plate.jpg", "yard.jpg", "night.jpg", "coins.png"]

for name in names:
    img = cv2.imread("img/" + name)   # [TODO] 사진을 읽는다 (폴더 이름 img/ 를 앞에 붙인다)
    h, w, ch = img.shape   # [TODO] img.shape 에서 세로 · 가로 · 채널 수를 꺼낸다
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)   # [TODO] 흑백으로 바꾼다
    mean = gray.mean()   # [TODO] 흑백 사진의 평균 밝기를 구한다
    print(f"{name:10} {w:4} x {h:<4} 채널 {ch}  평균 밝기 {mean:6.1f}")
