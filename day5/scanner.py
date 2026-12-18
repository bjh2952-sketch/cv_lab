import os
import cv2
import numpy as np

SOURCE = "img/plate.jpg"  # 이미지 경로, 영상 경로(.mp4 등), 또는 카메라 번호(0)
W, H = 600, 380

pts = []              # 사용자가 직접 찍은 4점
auto_enabled = True   # 점이 4개 미만일 때 자동 문서 검출 사용 여부 (a 키로 토글)


def order_points(quad):
    """네 꼭짓점을 [좌상, 우상, 우하, 좌하] 순서로 정렬"""
    rect = np.zeros((4, 2), dtype="float32")
    s = quad.sum(axis=1)
    rect[0] = quad[np.argmin(s)]
    rect[2] = quad[np.argmax(s)]

    diff = np.diff(quad, axis=1)
    rect[1] = quad[np.argmin(diff)]
    rect[3] = quad[np.argmax(diff)]
    return rect


def find_document_quad(frame):
    """Canny -> findContours -> approxPolyDP로 4각형 문서 윤곽 탐색"""
    h, w = frame.shape[:2]
    min_area = w * h * 0.08

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)
    edges = cv2.dilate(edges, np.ones((3, 3), np.uint8), iterations=1)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)

    for cnt in contours[:10]:
        area = cv2.contourArea(cnt)
        if area < min_area:
            break
        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
        if len(approx) == 4 and cv2.isContourConvex(approx):
            return order_points(approx.reshape(4, 2).astype("float32"))
    return None


def is_video_source(src):
    if isinstance(src, int):
        return True
    ext = os.path.splitext(str(src))[1].lower()
    return ext in {".mp4", ".avi", ".mov", ".mkv", ".webm", ".m4v"}


def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
        pts.append([x, y])


cv2.namedWindow("scanner")
cv2.setMouseCallback("scanner", on_mouse)
os.makedirs("out", exist_ok=True)

video_mode = is_video_source(SOURCE)
cap = None
static_img = None

if video_mode:
    cap = cv2.VideoCapture(SOURCE)
    if not cap.isOpened():
        raise RuntimeError(f"영상/카메라를 열 수 없습니다: {SOURCE}")
else:
    static_img = cv2.imread(SOURCE)
    if static_img is None:
        raise RuntimeError(f"이미지를 읽을 수 없습니다: {SOURCE}")

dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
last_frame = None
flat = None

while True:
    if video_mode:
        ret, frame = cap.read()
        if not ret or frame is None:
            # 영상 파일 끝이면 처음부터 재생, 마지막 프레임이 있으면 유지
            if isinstance(SOURCE, str):
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame = cap.read()
            if not ret or frame is None:
                if last_frame is None:
                    break
                frame = last_frame.copy()
        last_frame = frame.copy()
    else:
        frame = static_img.copy()

    view = frame.copy()
    active_pts = None

    if len(pts) == 4:
        active_pts = np.float32(pts)
        color = (0, 255, 255)  # 수동 지정: 노랑
    else:
        if auto_enabled:
            detected = find_document_quad(frame)
            if detected is not None:
                active_pts = detected
                color = (0, 255, 0)  # 자동 검출: 초록

    # 수동으로 찍은 점 표시
    for i, p in enumerate(pts):
        cv2.circle(view, (int(p[0]), int(p[1])), 8, (0, 255, 255), -1)
        cv2.putText(
            view, str(i), (int(p[0]) + 10, int(p[1]) - 10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2
        )

    if active_pts is not None:
        cv2.polylines(view, [np.int32(active_pts)], True, color, 2)
        M = cv2.getPerspectiveTransform(active_pts, dst)
        flat = cv2.warpPerspective(frame, M, (W, H))
        cv2.imshow("scan", flat)

    cv2.imshow("scanner", view)

    key = cv2.waitKey(20 if video_mode else 20) & 0xFF
    if key == ord("q"):
        break
    elif key == ord("r"):
        pts.clear()
        flat = None
    elif key == ord("a"):
        auto_enabled = not auto_enabled
    elif key == ord("s") and flat is not None:
        cv2.imwrite("out/d5_scan.png", flat)
        print("저장: out/d5_scan.png")

if cap is not None:
    cap.release()
cv2.destroyAllWindows()