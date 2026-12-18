import os
import cv2
import numpy as np

img = cv2.imread("img/board.jpg")
os.makedirs("out", exist_ok=True)

img_kr = cv2.imread("img/기판.jpg")              # 파일 이름이 한글
print(img_kr)
print(cv2.imwrite("out/결과.png", img))          # True 라고 하지만 파일 이름이 깨져서 저장된다

def imread_kr(path, flag=cv2.IMREAD_COLOR):
    data = np.fromfile(path, np.uint8)           # 파일을 숫자 줄로 읽고
    return cv2.imdecode(data, flag)              # 그 숫자를 사진으로 푼다

def imwrite_kr(path, img):
    ext = os.path.splitext(path)[1]              # ".png"
    ok, data = cv2.imencode(ext, img)            # 사진을 파일 내용으로 바꾸고
    if ok:
        data.tofile(path)                        # 그 내용을 파일로 쓴다
    return ok

img_kr = imread_kr("img/기판.jpg")
print(img_kr.shape)
print(imwrite_kr("out/결과.png", img_kr))
