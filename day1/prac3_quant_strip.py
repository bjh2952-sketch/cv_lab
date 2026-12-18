# 연습 3 · 밝기 단계를 줄여 가며 비교하기
#   흑백 사진을 2 · 4 · 8 · 16 단계로 양자화한 네 장을 옆으로 이어 붙인다.
#   기대 결과: 왼쪽(2단계)은 흑과 백뿐이고 오른쪽으로 갈수록 원본에 가까워진다. 단계마다 값이 몇 가지인지 출력된다 (사진에 없는 밝기가 있으면 단계 수보다 적다)
import cv2, os
import numpy as np

gray = cv2.imread(r"C:\cv_lab\img\chelsea.png", cv2.IMREAD_GRAYSCALE)

results = []
for L in [2, 4, 8, 16]:
    gap = 256 // L   # [TODO] 한 단계의 폭을 구한다
    q = gray // gap * gap   # [TODO] 양자화한다 (몫을 구한 뒤 다시 폭을 곱한다)
    print(L, "단계 →", np.unique(q).size, "가지 값")
    results.append(q)

strip = np.hstack(results)   # [TODO] 네 장을 옆으로 이어 붙인다 (np.hstack)

os.makedirs("out", exist_ok=True)
cv2.imwrite("out/p3_quant.png", strip)
cv2.imshow("quant", strip)
cv2.waitKey(0)
cv2.destroyAllWindows()
