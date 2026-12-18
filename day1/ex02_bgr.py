import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"    # 그래프에 한글을 쓰려면

candy = cv2.imread("img/smarties.png")
rgb = cv2.cvtColor(candy, cv2.COLOR_BGR2RGB)   # 순서를 바꾼다

fig, ax = plt.subplots(1, 2, figsize=(9, 4))
ax[0].imshow(candy); ax[0].set_title("BGR 그대로 (색이 뒤바뀐다)")
ax[1].imshow(rgb);   ax[1].set_title("RGB 로 바꾼 뒤")
plt.show()

b, g, r = cv2.split(candy)      # 채널 세 장으로 나눈다

cv2.imshow("B", b)
cv2.imshow("G", g)
cv2.imshow("R", r)
cv2.waitKey(0)
cv2.destroyAllWindows()

zero = np.zeros_like(b)                  # 같은 크기의 0
only_red = cv2.merge([zero, zero, r])    # B, G 자리에 0

cv2.imshow("candy", candy)
cv2.imshow("only_red", only_red)
cv2.waitKey(0)
cv2.destroyAllWindows()
