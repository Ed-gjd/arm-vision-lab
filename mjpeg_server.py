"""Serve live MJPEG streams of cameras 0 and 1 at http://127.0.0.1:8000/ (headless-safe)."""
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import cv2

CAMS = {}
for i in (0, 1):
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    if cap.isOpened():
        cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
        CAMS[i] = cap
        print(f"camera {i}: opened", flush=True)
    else:
        cap.release()
        print(f"camera {i}: FAILED", flush=True)

latest = {i: None for i in CAMS}
lock = threading.Lock()

def grabber(i, cap):
    while True:
        ok, fr = cap.read()
        if ok and fr is not None:
            ok2, jpg = cv2.imencode(".jpg", fr, [cv2.IMWRITE_JPEG_QUALITY, 80])
            if ok2:
                with lock:
                    latest[i] = jpg.tobytes()
        else:
            time.sleep(0.05)

for i, cap in CAMS.items():
    threading.Thread(target=grabber, args=(i, cap), daemon=True).start()

PAGE = """<html><head><title>arm cameras</title>
<style>body{background:#111;color:#ddd;font-family:sans-serif;text-align:center}
img{border:1px solid #444;margin:6px}</style></head><body>
<h3>arm cameras LIVE (index 0 left, index 1 right)</h3>
<div><img src="/stream/0" width="640"><img src="/stream/1" width="640"></div>
</body></html>"""

class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path.startswith("/stream/"):
            try:
                idx = int(self.path.split("/")[-1])
            except ValueError:
                self.send_error(400)
                return
            self.send_response(200)
            self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
            self.end_headers()
            try:
                while True:
                    with lock:
                        jpg = latest.get(idx)
                    if jpg:
                        self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: " + str(len(jpg)).encode() + b"\r\n\r\n")
                        self.wfile.write(jpg + b"\r\n")
                    time.sleep(1 / 15)
            except (BrokenPipeError, ConnectionResetError):
                pass
        else:
            self.send_error(404)

print("serving on http://127.0.0.1:8000/", flush=True)
ThreadingHTTPServer(("127.0.0.1", 8000), H).serve_forever()
