# 연습 8 — 쓰러짐 감지기 ([TODO] 를 채운다 · 지시사항은 prac7_8_쓰러짐감지_지시사항.md)
#   영상 video/fall_test.mp4 : 실제 사람이 넘어지는 장면 4번 + 걷기 · 앉기 같은 일상 동작 3번
#   기대 결과: 터미널에 「1번째 쓰러짐!」 ~ 「4번째 쓰러짐!」 이 한 번씩, 끝에 「쓰러짐 4번」
#             out/fall_1.jpg ~ fall_4.jpg 가 저장된다 (도전)
from pathlib import Path
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

SOURCE = r"C:\cv_lab\video\fall_test.mp4"   # 0 이면 웹캠 · "phone" 이면 휴대폰
HOLD = 10                        # 이만큼(장) 이어져야 인정 (30장 = 1초)

buf = Path("models/pose_landmarker_lite.task").read_bytes()
options = vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_buffer=buf))
detector = vision.PoseLandmarker.create_from_options(options)

if SOURCE == "phone":
    from phonecam import PhoneCam
    cap = PhoneCam()
else:
    cap = cv2.VideoCapture(SOURCE)

Path("out").mkdir(exist_ok=True)
lying = 0          # 누운 장면이 몇 장째 이어지나
standing = 0       # 선 장면이 몇 장째 이어지나
fallen = False     # 지금 쓰러져 있는 상태인가
falls = 0          # 쓰러진 횟수

while True:
    ok, frame = cap.read()
    if not ok:
        break
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))

    if result.pose_landmarks:                 # 사람이 안 보이면 셈을 그대로 둔다
        p = result.pose_landmarks[0]
        sx, sy = (p[11].x + p[12].x) / 2 * w, (p[11].y + p[12].y) / 2 * h
        hx, hy = (p[23].x + p[24].x) / 2 * w, (p[23].y + p[24].y) / 2 * h
        cv2.line(frame, (int(sx), int(sy)), (int(hx), int(hy)), (0, 255, 255), 4)

        # [TODO 1] 누웠으면 lying 1 늘리고 standing 0, 섰으면 반대로
        if abs(hx - sx) > abs(hy - sy):          # 연습 7 의 누움 조건
            lying = lying + 1      # 1 늘린다
            standing = 0
        else:
            standing = standing + 1   # 1 늘린다
            lying = 0


    # [TODO 2] HOLD 장 넘게 누웠고 아직 쓰러짐 상태가 아니면 → 쓰러짐 (한 번만 센다)
    if lying >= HOLD and not fallen:
        fallen = True
        falls += 1
        print(f"{falls}번째 쓰러짐!")
        # 도전: 이 순간의 frame 을 out/fall_번호.jpg 로 저장 (cv2.imwrite)
        print(f'{falls}번째 쓰러짐!')
        cv2.imwrite(f'out/fall_{falls}.jpg', frame)

    # [TODO 3] HOLD 장 넘게 서 있으면 → 일어났다
    if standing >= HOLD and fallen:
        fallen = False
        print("일어났다")

    if fallen:
        cv2.rectangle(frame, (0, 0), (w - 1, h - 1), (0, 0, 255), 12)
        cv2.putText(frame, "FALL!", (15, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)
    else:
        cv2.putText(frame, "OK", (15, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 200, 0), 4)
    cv2.putText(frame, f"falls: {falls}", (15, h - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("fall", frame)
    if cv2.waitKey(30) == ord("q"):
        break

print(f"쓰러짐 {falls}번")
cap.release()
cv2.destroyAllWindows()
