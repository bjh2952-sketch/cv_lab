# 웹캠이 없으면: 휴대폰을 카메라로 (ex09_camera.py 의 휴대폰 버전)
#   준비: pip install cryptography   (처음 한 번)
#   실행하면 터미널에 주소가 나온다. 폰 브라우저로 그 주소에 들어간다.
import sys; sys.path.append(".")
from phonecam import PhoneCam
import cv2

cap = PhoneCam()             # cv2.VideoCapture(0, cv2.CAP_DSHOW) 자리에

while True:
    ok, frame = cap.read()   # 폰이 접속할 때까지 기다린다
    if not ok:
        break

    cv2.imshow("camera", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
