"""Probe intermediate resolutions for two simultaneous cameras."""
import time

import cv2


def try_open(idx, w, h, fps, fourcc="MJPG"):
    cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
    if not cap.isOpened():
        cap.release()
        return None
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*fourcc))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, w)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h)
    cap.set(cv2.CAP_PROP_FPS, fps)
    for _ in range(8):
        ok, fr = cap.read()
    if ok and fr is not None:
        return cap
    cap.release()
    return None


scenarios = [
    ("both 640@15 MJPG", 640, 480, 15),
    ("both 480x360@30 MJPG", 480, 360, 30),
    ("both 480x360@15 MJPG", 480, 360, 15),
    ("both 640@10 MJPG", 640, 480, 10),
]
for name, w, h, fps in scenarios:
    c0 = try_open(0, w, h, fps)
    c1 = try_open(1, w, h, fps)
    ok = c0 is not None and c1 is not None
    res = []
    if ok:
        for c in (c0, c1):
            n = 0
            last = None
            for _ in range(10):
                r, fr = c.read()
                if r and fr is not None:
                    n += 1
                    last = fr
            res.append((n, last.shape if last is not None else None))
    print(name, "->", "OK" if ok else "FAIL", res)
    for c in (c0, c1):
        if c is not None:
            c.release()
    time.sleep(0.5)
