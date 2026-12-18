# 연습 6 — CCTV 영상의 얼굴 가리기 ([TODO] 를 채운다)
#   현장 영상을 밖으로 내보낼 때는 작업자의 얼굴을 가려야 한다. 영상의 장마다 얼굴을 찾아 그 자리만 흐리게 만든다.
#   (얼굴 찾기는 오늘, 일부만 흐리게 하기는 목요일의 ROI 블러다)
#   기대 결과: blur 창에서 얼굴만 뭉개진 영상이 재생된다. 끝나면 터미널에 「60 장 가운데 60 장에서 얼굴을 가렸다」
#   웹캠으로 하려면 SOURCE 를 0 으로 바꾼다 (q 로 끝낸다)
from pathlib import Path
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

SOURCE = "video/hand.avi"            # 웹캠은 0

buf = Path("models/blaze_face_short_range.tflite").read_bytes()
options = vision.FaceDetectorOptions(
    base_options=BaseOptions(model_asset_buffer=buf))
detector = vision.FaceDetector.create_from_options(options)

cap = cv2.VideoCapture(SOURCE)
total = 0                            # 읽은 장 수
hidden = 0                           # 얼굴을 가린 장 수

while True:
    ok, frame = cap.read()
    if not ok:
        break
    total += 1
    h, w = frame.shape[:2]

    # [TODO 1] frame 을 RGB 로 바꿔 detector.detect 에 넘기고 결과를 result 에 담는다

    for d in result.detections:
        b = d.bounding_box
        # 상자가 화면 밖으로 나가지 않게 자른다
        x1, y1 = max(0, b.origin_x), max(0, b.origin_y)
        x2, y2 = min(w, b.origin_x + b.width), min(h, b.origin_y + b.height)
        # [TODO 2] 상자 부분(y1:y2, x1:x2)을 GaussianBlur (51, 51) 로 흐리게 바꾼다

    # [TODO 3] 이 장에서 얼굴을 하나라도 찾았으면 hidden 을 1 늘린다

    cv2.imshow("blur", frame)
    if cv2.waitKey(30) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
print(total, "장 가운데", hidden, "장에서 얼굴을 가렸다")
