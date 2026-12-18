import cv2
import numpy as np

img = cv2.imread("img/board.jpg")
cv2.putText(img, "불량 NG", (30, 60), cv2.FONT_HERSHEY_SIMPLEX,
            1.5, (0, 0, 255), 3, cv2.LINE_AA)

cv2.imshow("putText", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "C:/Windows/Fonts/malgun.ttf"          # 맑은 고딕

def put_korean(img, text, org, size=40, color=(255, 255, 255)):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))   # OpenCV → Pillow
    draw = ImageDraw.Draw(pil)
    font = ImageFont.truetype(FONT_PATH, size)
    b, g, r = color                                # 색은 BGR 로 받아서
    draw.text(org, text, font=font, fill=(r, g, b))               # RGB 로 넘긴다
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)         # Pillow → OpenCV

img = cv2.imread("img/board.jpg")
img = put_korean(img, "불량 NG: 납땜 누락", (30, 20), 48, (0, 0, 255))

cv2.imshow("put_korean", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
