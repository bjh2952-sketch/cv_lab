# 연습 5 · 트랙바로 샤프닝 세기 조절하기
#   샤프닝 = 원본 + (원본 - 흐린 사진) × 세기.  세기(amount)와 흐림의 정도(sigma)를
#   트랙바로 바꿔 가며, 어디서부터 사진이 거칠어지는지 눈으로 찾는다.
#   기대 결과: amount 를 올릴수록 기판의 글자와 선이 또렷해지다가 흰 테두리가 생기며 거칠어진다.
#             화면 왼쪽 위에 지금 값이 노란 글자로 나온다. s 저장, q 끝내기.
import cv2

img = cv2.imread("img/board.jpg")

def nothing(pos):
    pass

cv2.namedWindow("sharpen")
# [TODO 1] "sharpen" 창에 트랙바 두 개를 만든다: "amount" (처음 5, 최대 30), "sigma" (처음 3, 최대 10)

while True:
    # [TODO 2] 두 트랙바의 값을 읽는다. amount 는 10 으로 나누고, sigma 는 1 보다 작아지지 않게 한다
    amount = 0.5
    sigma = 3

    # [TODO 3] img 를 cv2.GaussianBlur(img, (0, 0), sigma) 로 흐리게 한 뒤,
    #          cv2.addWeighted 로 원본 × (1 + amount) - 흐린 사진 × amount 를 구한다
    sharp = img.copy()

    text = "amount " + str(amount) + "  sigma " + str(sigma)
    cv2.putText(sharp, text, (10, 34), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.imshow("sharpen", sharp)

    key = cv2.waitKey(30)
    if key == ord("s"):
        cv2.imwrite("out/prac5_result.png", sharp)
    elif key == ord("q"):
        break

cv2.destroyAllWindows()
