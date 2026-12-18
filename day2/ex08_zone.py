import cv2
import numpy as np

cap = cv2.VideoCapture("video/cctv.avi")
ok, frame = cap.read()
cap.release()

# 위험 구역의 네 꼭짓점 (x, y)
zone = np.array([[300, 300], 
                 [700, 230], 
                 [760, 330], 
                 [380, 440]])

overlay = frame.copy()
cv2.fillPoly(overlay, [zone], (0, 0, 255))     # 속을 채운 다각형
# overlay 35% + frame 65% 로 섞는다 (반투명)
view = cv2.addWeighted(overlay, 0.35, frame, 0.65, 0)
cv2.polylines(view, [zone], True, (0, 0, 255), 3)   # 테두리
cv2.putText(view, "DANGER ZONE", (300, 215), cv2.FONT_HERSHEY_SIMPLEX,
            1.0, (0, 0, 255), 3, cv2.LINE_AA)

cv2.imshow("zone", view)
cv2.waitKey(0)
cv2.destroyAllWindows()
