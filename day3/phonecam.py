"""휴대폰을 카메라로 쓰기 — 앱 설치 없이 폰 브라우저로 영상을 PC 에 보낸다.

웹캠이 없을 때, cv2.VideoCapture(0, cv2.CAP_DSHOW) 가 있던 자리를 이렇게 바꾼다:

    import sys; sys.path.append(".")      # cv_lab 폴더의 phonecam.py 를 찾게 한다
    from phonecam import PhoneCam
    cap = PhoneCam()            # 주소를 터미널에 알려 준다. 폰 브라우저로 그 주소에 들어간다.
    ok, frame = cap.read()      # 나머지는 cv2.VideoCapture 와 같다 (폰이 접속할 때까지 기다린다)

준비: pip install cryptography   (인증서를 만드는 데 쓴다)

단독 실행:  python phonecam.py   (폰 화면을 창에 띄운다. q 로 끝낸다)

조건: 폰과 PC 가 같은 와이파이. 처음 실행하면 윈도우 방화벽이 물어본다 → "액세스 허용".
폰 브라우저가 "연결이 비공개로 설정되어 있지 않습니다" 라고 하면 고급 → 계속 진행.
(카메라는 https 에서만 열리는데, 우리 PC 가 만든 인증서라 브라우저가 한 번 물어보는 것이다.)
"""
import datetime, http.server, ipaddress, os, socket, ssl, tempfile, threading, time
import cv2
import numpy as np

PAGE = """<!doctype html><html lang="ko"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>폰 카메라</title>
<style>body{font-family:sans-serif;margin:16px;background:#111;color:#eee}video{width:100%;border-radius:12px}
button{font-size:20px;padding:12px 20px;margin:8px 8px 8px 0;border-radius:10px;border:0}p{font-size:18px}</style>
<p id="s">카메라를 여는 중… (권한을 묻으면 허용)</p>
<video id="v" autoplay playsinline muted></video>
<p><button id="flip">앞/뒤 카메라 바꾸기</button></p>
<canvas id="c" style="display:none"></canvas>
<script>
const v = document.getElementById("v"), c = document.getElementById("c"), s = document.getElementById("s");
let facing = "environment", stream = null, sent = 0, flying = 0;
async function start() {
  if (stream) stream.getTracks().forEach(t => t.stop());
  try {
    stream = await navigator.mediaDevices.getUserMedia({video: {facingMode: facing, width: {ideal: 640}, height: {ideal: 480}, frameRate: {ideal: 30}}, audio: false});
    v.srcObject = stream; s.textContent = "보내는 중…";
  } catch (e) { s.textContent = "카메라를 열지 못했습니다: " + e.name; }
}
document.getElementById("flip").onclick = () => { facing = facing === "environment" ? "user" : "environment"; start(); };
function next() {                   // 카메라가 새 장면을 낼 때마다 한 번
  if (v.requestVideoFrameCallback) v.requestVideoFrameCallback(shot); else requestAnimationFrame(shot);
}
async function shot() {
  next();
  if (flying >= 4 || !v.videoWidth) return;      // 밀리면 쌓지 않고 버린다 (그래야 늦어지지 않는다)
  flying++;
  const n = Date.now();
  c.width = v.videoWidth; c.height = v.videoHeight;
  c.getContext("2d").drawImage(v, 0, 0);
  try {
    const b = await new Promise(r => c.toBlob(r, "image/jpeg", 0.7));
    await fetch("/frame?n=" + n, {method: "POST", body: b}); sent++;
  } catch (e) { s.textContent = "PC 와 연결이 끊겼습니다"; await new Promise(r => setTimeout(r, 500)); }
  flying--;
}
setInterval(() => { if (sent) s.textContent = "보내는 중 · 초당 " + sent + "장"; sent = 0; }, 1000);
start(); next();
</script></html>"""


def my_ip():
    """같은 공유기에 붙은 다른 기기가 나를 부르는 주소."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))      # 실제로 보내지는 않는다. 어느 랜카드로 나가는지만 본다
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def _make_cert(ip):
    """이 PC 전용 인증서를 그 자리에서 만든다 (하루짜리)."""
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import NameOID
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "phonecam")])
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
            .serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(minutes=5))
            .not_valid_after(now + datetime.timedelta(days=1))
            .add_extension(x509.SubjectAlternativeName([x509.IPAddress(ipaddress.ip_address(ip)), x509.DNSName("localhost")]), False)
            .sign(key, hashes.SHA256()))
    d = tempfile.mkdtemp(prefix="phonecam_")
    cf, kf = os.path.join(d, "cert.pem"), os.path.join(d, "key.pem")
    open(cf, "wb").write(cert.public_bytes(serialization.Encoding.PEM))
    open(kf, "wb").write(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL,
                                           serialization.NoEncryption()))
    return cf, kf


class PhoneCam:
    """폰 브라우저가 보내는 사진을 받아 cv2.VideoCapture 처럼 내준다."""

    def __init__(self, port=8443, quiet=False, host="0.0.0.0", wait=120):
        self.wait = wait                # 첫 장을 기다리는 시간(초). 0 이면 기다리지 않는다
        self.frame, self.count, self.lock = None, 0, threading.Lock()
        self.last = 0                   # 마지막으로 받은 사진이 찍힌 시각(ms)
        self.ip = my_ip()
        self.url = f"https://{self.ip}:{port}"
        cam = self

        class H(http.server.BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"       # 한 번 맺은 연결을 계속 쓴다 (사진마다 새로 맺으면 느리다)
            disable_nagle_algorithm = True

            def do_GET(self):
                body = PAGE.encode("utf-8")
                self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

            def do_POST(self):
                data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
                img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
                n = int(self.path.partition("n=")[2] or 0)
                if img is not None:
                    with cam.lock:
                        if not 0 < cam.last - n < 2000:     # 늦게 도착한 옛 사진은 버린다
                            cam.frame, cam.count, cam.last = img, cam.count + 1, n
                self.send_response(204); self.end_headers()

            def log_message(self, *a):      # 요청마다 한 줄씩 찍히는 기록을 끈다
                pass

        self.server = http.server.ThreadingHTTPServer((host, port), H)
        self.server.handle_error = lambda *a: None      # 폰이 연결을 끊어도 오류를 찍지 않는다
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(*_make_cert(self.ip))
        self.server.socket = ctx.wrap_socket(self.server.socket, server_side=True,
                                             do_handshake_on_connect=False)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        if not quiet:
            print("폰 브라우저 주소창에 입력:", self.url)
            print("(같은 와이파이 · 경고가 나오면 고급 → 계속 진행 · 카메라 권한 허용)")

    def isOpened(self):
        return True

    def read(self):
        t0 = time.time()
        while self.frame is None and time.time() - t0 < self.wait:   # 폰이 접속할 때까지 기다린다
            time.sleep(0.05)
        self.wait = 0                   # 기다리는 것은 처음 한 번만
        with self.lock:
            if self.frame is None:
                return False, None
            return True, self.frame.copy()

    def get(self, prop):
        """cap.get(cv2.CAP_PROP_FRAME_WIDTH) 처럼 쓴다. 첫 장이 올 때까지 기다린 뒤 그 크기를 알려 준다."""
        ok, f = self.read()
        if not ok:
            return 0.0
        return {cv2.CAP_PROP_FRAME_WIDTH: float(f.shape[1]), cv2.CAP_PROP_FRAME_HEIGHT: float(f.shape[0]),
                cv2.CAP_PROP_FPS: 20.0}.get(prop, 0.0)

    def set(self, prop, value):
        return False

    def release(self):
        self.server.shutdown()


if __name__ == "__main__":
    cap = PhoneCam(wait=0)
    wait = np.zeros((240, 640, 3), np.uint8)
    cv2.putText(wait, "waiting for phone...", (20, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
    cv2.putText(wait, cap.url, (20, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
    while True:
        ok, frame = cap.read()
        cv2.imshow("phonecam", frame if ok else wait)
        if cv2.waitKey(30) == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()