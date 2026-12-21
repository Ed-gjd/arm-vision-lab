"""Deep camera probe: DSHOW + MSMF, long warm-up, report brightness stats."""
import cv2
import time

def probe(backend, name):
    for i in range(4):
        cap = cv2.VideoCapture(i, backend)
        if not cap.isOpened():
            cap.release()
            continue
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        last = None
        n = 0
        t0 = time.time()
        while time.time() - t0 < 2.0:
            ok, frame = cap.read()
            if ok and frame is not None:
                last = frame
                n += 1
        cap.release()
        if last is not None:
            m = last.mean()
            mx = int(last.max())
            fn = f"camD_{name}_{i}.png"
            cv2.imwrite(fn, last)
            print(f"[{name}] index {i}: frames={n} mean={m:.1f} max={mx} -> {fn}")
        else:
            print(f"[{name}] index {i}: opened, 0 frames")

probe(cv2.CAP_DSHOW, "dshow")
probe(cv2.CAP_MSMF, "msmf")
