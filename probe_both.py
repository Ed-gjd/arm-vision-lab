"""Find a working combo for opening BOTH cameras simultaneously."""
import time

import cv2


def try_open(idx, backend, w, h, fourcc="MJPG"):
    cap = cv2.VideoCapture(idx, backend)
    if not cap.isOpened():
        cap.release()
        return None
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*fourcc))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, w)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h)
    cap.set(cv2.CAP_PROP_FPS, 30)
    for _ in range(5):
        ok, fr = cap.read()
    if ok and fr is not None:
        return cap
    cap.release()
    return None


def read10(cap):
    ok = 0
    last = None
    for _ in range(10):
        r, fr = cap.read()
        if r and fr is not None:
            ok += 1
            last = fr
    return ok, last


scenarios = [
    ("A: only idx1 DSHOW MJPG 640", [(1, cv2.CAP_DSHOW, 640, 480)]),
    ("B: only idx1 MSMF MJPG 640", [(1, cv2.CAP_MSMF, 640, 480)]),
    ("C: both DSHOW MJPG 640", [(0, cv2.CAP_DSHOW, 640, 480), (1, cv2.CAP_DSHOW, 640, 480)]),
    ("D: both DSHOW MJPG 320@15", [(0, cv2.CAP_DSHOW, 320, 240), (1, cv2.CAP_DSHOW, 320, 240)]),
    ("E: both DSHOW YUY2 320", [(0, cv2.CAP_DSHOW, 320, 240), (1, cv2.CAP_DSHOW, 320, 240)]),
]

for name, items in scenarios:
    caps = []
    okall = True
    for idx, backend, w, h in items:
        caps.append(try_open(idx, backend, w, h))
    if any(c is None for c in caps):
        print(name, "-> OPEN FAIL", [c is not None for c in caps])
    else:
        res = []
        for i, c in zip([it[0] for it in items], caps):
            n, fr = read10(c)
            res.append((i, n, None if fr is None else round(fr.mean(), 1)))
        print(name, "-> OK", res)
    for c in caps:
        if c is not None:
            c.release()
    time.sleep(0.5)
