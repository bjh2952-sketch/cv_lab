# 실습: 쓰러짐 감지기 만들기

혼자 사는 어르신의 방, 공장 바닥, 병원 복도에서는 사람이 쓰러진 뒤 아무도 모르는 일이 생깁니다.
카메라가 사람의 자세를 읽어 **쓰러지면 바로 경고**하는 감지기를 만듭니다.

- 연습 7 (`prac7_fall_photo.py`): 사진 속 사람이 **서 있나, 누웠나** 판정
- 연습 8 (`prac8_fall_cam.py`): 실제 쓰러짐 영상에서 **쓰러진 횟수**를 센다

두 파일 모두 `cv_lab` 폴더에서 실행합니다. 빈칸 `___` 을 채우면 완성됩니다.

---

## 먼저 읽을 문서

MediaPipe 공식 문서 **Pose Landmarker**
<https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker>

| 문서에서 볼 곳 | 알아낼 것 |
|---|---|
| **Models** 절의 그림 *33 pose landmarks* | 몸의 점 33개 번호 — 어깨 · 엉덩이가 몇 번인가 |
| **Task outputs** 절 | 점의 `x`, `y` 는 0 ~ 1 비율 → 화소로 바꾸려면 `x * 가로`, `y * 세로` |
| **Python** 탭 (`?tab=Python` 또는 페이지의 Python 버튼) | `PoseLandmarker`, `detect()` 쓰는 법 — 연습 파일에 이미 들어 있다 |

결과는 `result.pose_landmarks[0]` 이 첫 번째 사람의 점 33개입니다. `p[번호].x`, `p[번호].y` 로 읽습니다.

---

## 판정 규칙

```
어깨 가운데 ●
            \        몸통 = 어깨 가운데 ↔ 엉덩이 가운데
             \
  엉덩이 가운데 ●

  가로 길이 = |엉덩이 x − 어깨 x|
  세로 길이 = |엉덩이 y − 어깨 y|

  가로 길이 > 세로 길이  →  누웠다
```

서 있으면 몸통이 세로로 길고, 바닥에 누우면 가로로 깁니다.
어깨 두 점, 엉덩이 두 점의 **가운데**를 쓰는 까닭은 한쪽 점이 가려져도 흔들림이 적기 때문입니다.

---

## 연습 7 — 사진 판정 (`prac7_fall_photo.py`)

### 지시사항

1. **[TODO 1]** 문서의 점 번호 그림을 보고 `torso()` 의 `p[___]` 여덟 칸을 채운다.
   어깨 가운데 `(sx, sy)` 는 왼 · 오른 어깨의 평균, 엉덩이 가운데 `(hx, hy)` 는 왼 · 오른 엉덩이의 평균이다.
2. **[TODO 2]** `is_lying()` 이 판정 규칙대로 `True` / `False` 를 돌려주게 한 줄을 채운다. 절댓값은 `abs()`.

### 기대 결과

```
img/stand.jpg 서 있음
img/lying.jpg 누움
img/yoga_class.jpg 누움
```

`pose` 창에 사진 세 장이 나란히 나오고, 몸통에 노란 선 · 왼쪽 위에 `STAND` / `LYING` 이 적힙니다.

---

## 연습 8 — 쓰러짐 감지기 (`prac8_fall_cam.py`)

영상 `video/fall_test.mp4` (34초) 에는 실제 사람이 사무실 바닥에 **넘어지는 장면 4번**과
걷기 · 앉기 같은 **일상 동작 3번**이 들어 있습니다. 일상 동작에는 경고가 울리면 안 됩니다.

### 장면 한 장만 보고 정하면 안 되는 까닭

자세 추정은 장면마다 조금씩 흔들립니다. 실제 영상에서 판정을 찍어 보면 이렇습니다.
(`s` 섰다 · `L` 누웠다 · `.` 사람을 못 찾았다)

```
sssssssssssLLLLLLLLLLLLLLLLLs.s.LL..LLLLLLLL....
           ↑ 넘어짐        ↑ 한두 장 잘못 읽음
```

그래서 **같은 판정이 `HOLD` 장 이어질 때만** 인정합니다.

| 변수 | 뜻 |
|---|---|
| `lying` | 누운 장면이 몇 장째 이어지나 |
| `standing` | 선 장면이 몇 장째 이어지나 |
| `fallen` | 지금 쓰러져 있는 상태인가 (`True` / `False`) |
| `falls` | 쓰러진 횟수 |

### 지시사항

1. **[TODO 1]** 누웠으면 `lying` 을 1 늘리고 `standing` 은 0, 섰으면 `standing` 을 1 늘리고 `lying` 은 0.
   누움 조건은 연습 7 의 `is_lying` 과 같다.
2. **[TODO 2]** `lying` 이 `HOLD` 이상이고 **아직 쓰러짐 상태가 아니면** → `fallen` 을 `True` 로, `falls` 를 1 늘린다.
   이미 쓰러져 있으면 다시 세지 않는다. 한 번 넘어졌는데 여러 번 세면 안 된다.
3. **[TODO 3]** `standing` 이 `HOLD` 이상이면 일어난 것 → `fallen` 을 `False` 로.

### 기대 결과

```
1번째 쓰러짐!
2번째 쓰러짐!
3번째 쓰러짐!
4번째 쓰러짐!
쓰러짐 4번
```

`fall` 창에서 쓰러져 있는 동안 빨간 테두리와 `FALL!`, 평소에는 초록 `OK` 가 나옵니다.

### 도전

1. **증거 사진**: 쓰러짐을 센 순간의 `frame` 을 `out/fall_1.jpg`, `out/fall_2.jpg` … 로 저장한다 (`cv2.imwrite`).
2. **내 몸으로 시험**: `SOURCE = 0` 으로 바꿔 웹캠 앞에서 바닥에 눕거나 옆으로 기울여 본다.
   카메라가 온몸(적어도 어깨와 엉덩이)을 보도록 멀리 둔다. 휴대폰 카메라는 `SOURCE = "phone"`.
3. **생각해 보기**: 침대에 천천히 누워 쉬는 것도 이 규칙으로는 쓰러짐이 된다.
   "넘어짐"과 "누워 쉬기"를 가르려면 무엇을 더 보면 될까? (힌트: 누운 상태가 되기까지 걸린 장 수)

---

## 자료 출처

- `video/fall_test.mp4` — UR Fall Detection Dataset (B. Kwolek, M. Kepski, University of Rzeszow), CC BY-NC-SA 4.0, 비영리 교육용. 장면 7개를 이어 붙임.
  B. Kwolek, M. Kepski, *Human fall detection on embedded platform using depth maps and wireless accelerometer*, Computer Methods and Programs in Biomedicine 117(3), 2014.
- `img/stand.jpg` — Joshua Tree National Park, *Park Ranger in Ryan Mountain Yoga Pose*, 퍼블릭 도메인 (Wikimedia Commons)
- `img/lying.jpg` — Lyu vishal020, *Vishal savasana*, CC BY 4.0 (Wikimedia Commons)
- `img/yoga_class.jpg` — U.S. Navy, *USS Theodore Roosevelt operations 150920-N-CH038-050*, 퍼블릭 도메인 (Wikimedia Commons)
