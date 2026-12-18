# 연습 1 · 카메라 상태 진단
#   현장 카메라 네 대의 화면을 히스토그램만 보고 판정한다.
#   (조명이 꺼졌나 · 너무 밝은가 · 렌즈가 뿌연가)
#   기대 결과: cam1 OK / cam2 DARK / cam3 BRIGHT / cam4 LOW CONTRAST
import cv2

def diagnose(gray):
    """흑백 사진을 받아 "DARK" · "BRIGHT" · "LOW CONTRAST" · "OK" 중 하나를 돌려준다."""
    # [TODO 1] 히스토그램(256칸)을 구한다
    hist = cv2.calcHist(([gray]), [0], None, [256], [0, 256])

    # [TODO 2] 어두운 화소(밝기 0 ~ 63)와 밝은 화소(192 ~ 255)의 비율
    dark = hist[:64].sum() / gray.size
    bright = hist[192:].sum() / gray.size

    # [TODO 3] 어두운 화소가 70% 를 넘으면 "DARK", 밝은 화소가 70% 를
    #          넘으면 "BRIGHT", 표준편차가 25 보다 작으면 "LOW CONTRAST"
    if dark > 0.7:
        return 'DARK'
    if bright > 0.7:
        return 'BRIGHT'
    if gray.std() < 25:
        return 'LOW CONTRAST'

    return "OK"

if __name__ == "__main__":
    yard = cv2.imread("img/yard.jpg", cv2.IMREAD_GRAYSCALE)
    cams = {"cam1": yard, # raw(원본)
            "cam2": cv2.imread("img/yard_dark.jpg", cv2.IMREAD_GRAYSCALE), # dark
            "cam3": cv2.add(yard, 110), # bright
            "cam4": cv2.convertScaleAbs(yard, alpha=0.3, beta=90)} # low

    for name, gray in cams.items():
        result = diagnose(gray)
        print(name, result)
        cv2.rectangle(gray, (0, 0), (560, 90), 0, -1)       # 검은 바탕
        cv2.putText(gray, result, (15, 65),                 # 흰 글자
                    cv2.FONT_HERSHEY_SIMPLEX, 2, 255, 4)
        cv2.imshow(name, gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
