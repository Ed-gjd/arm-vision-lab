"""Open camera 0 (320) first, then camera 1 (640); verify both stream."""
import time
import cv2

def open_cam(idx, w, h):
    cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
    if not cap.isOpened():
        cap.release()
        return None
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, w)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h)
    for _ in range(5):
        ok, fr = cap.read()
    if ok and fr is not None:
        return cap
    cap.release()
    return None

c0 = open_cam(0, 320, 240)
print("cam0:", "OK" if c0 else "FAIL")
time.sleep(0.3)
c1 = open_cam(1, 640, 480)
print("cam1:", "OK" if c1 else "FAIL")

if c0 and c1:
    for name, c in (("0", c0), ("1", c1)):
        n = 0
        shape = None
        for _ in range(15):
            ok, fr = c.read()
            if ok and fr is not None:
                n += 1
                shape = fr.shape
        print(f"cam{name}: frames {n}/15 shape={shape}")
for c in (c0, c1):
    if c:
        c.release()
