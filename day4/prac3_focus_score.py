# 연습 3 · 선명도 점수로 초점 불량 찾기
#   검사 카메라의 초점이 풀리면 윤곽선이 약해진다. 소벨 필터로 구한 윤곽선 크기의 평균을
#   「선명도 점수」 로 삼아, 점수가 LIMIT 보다 낮은 사진을 초점 불량(NG)으로 판정한다.
#   기대 결과: A 는 OK, 흐리게 만든 B 와 C 는 NG 로 출력되고,
#             세 사진이 옆으로 나란히 붙은 창에 점수와 판정이 초록(OK) · 빨강(NG) 글자로 적힌다.
import cv2
import numpy as np

LIMIT = 100   # 이 점수보다 낮으면 초점 불량

def sharpness(gray):
    # [TODO 1] cv2.Sobel 로 가로(dx) · 세로(dy) 미분을 실수(cv2.CV_32F)로 구한다
    # [TODO 2] cv2.magnitude 로 크기를 구하고, 그 평균을 float 로 돌려준다
    dx = cv2.Sobel(gray, cv2.CV_32F, 1, 0)
    dy = cv2.Sobel(gray, cv2.CV_32F, 0, 1)
    return float(cv2.magnitude(dx, dy).mean())

gray = cv2.imread("img/board.jpg", cv2.IMREAD_GRAYSCALE)
shots = [("A", gray),
         ("B", cv2.GaussianBlur(gray, (5, 5), 0)),
         ("C", cv2.GaussianBlur(gray, (15, 15), 0))]

views = []
for name, g in shots:
    score = sharpness(g)
    # [TODO 3] 점수가 LIMIT 이상이면 ok 를 True 로 한다
    ok = score >= LIMIT
    print(name, "선명도", round(score, 1), "→", "OK" if ok else "NG")

    view = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)[120:360, 160:480]
    color = (0, 200, 0) if ok else (0, 0, 255)
    text = name + " " + str(round(score)) + (" OK" if ok else " NG")
    cv2.putText(view, text, (10, 34), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3)
    views.append(view)

result = np.hstack(views)
cv2.imwrite("out/prac3_result.png", result)
cv2.imshow("focus check", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
