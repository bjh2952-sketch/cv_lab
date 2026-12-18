import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"

gray = cv2.imread("img/yard.jpg", cv2.IMREAD_GRAYSCALE)
print(gray.shape, gray.size)

# calcHist([영상], [채널], 마스크, [칸 수], [값의 범위])
hist = cv2.calcHist([gray], [0], None, [256], [0, 256])

print(hist.shape)             # 밝기 0 ~ 255 마다 화소 수
print(hist[100])              # 밝기가 100 인 화소의 수
print(hist.sum(), gray.size)  # 다 더하면 전체 화소 수

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
ax[0].imshow(gray, cmap="gray", vmin=0, vmax=255)
ax[0].set_title("사진")
ax[1].plot(hist, color="black")
ax[1].set_title("히스토그램")
ax[1].set_xlabel("밝기 (0 ~ 255)")
ax[1].set_ylabel("화소 수")
plt.show()

color = cv2.imread("img/smarties.png")

plt.figure(figsize=(7, 3.8))
for i, c in enumerate(["blue", "green", "red"]):       # B, G, R 순서
    h = cv2.calcHist([color], [i], None, [256], [0, 256])
    plt.plot(h, color=c)
plt.ylim(0, 6000)
plt.xlabel("밝기 (0 ~ 255)")
plt.ylabel("화소 수")
plt.show()
