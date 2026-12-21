"""Try forcing MJPG / YUY2 fourcc and different sizes on the two real cameras."""
import cv2
import time

FOURCCS = [("MJPG", cv2.VideoWriter_fourcc(*"MJPG")), ("YUY2", cv2.VideoWriter_fourcc(*"YUY2")), ("NV12", cv2.VideoWriter_fourcc(*"NV12"))]

for i in (0, 1):
    for tag, fcc in FOURCCS:
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if not cap.isOpened():
            cap.release()
            continue
        cap.set(cv2.CAP_PROP_FOURCC, fcc)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        last = None
        n = 0
        t0 = time.time()
        while time.time() - t0 < 1.5:
            ok, fr = cap.read()
            if ok and fr is not None:
                last = fr
                n += 1
        cap.release()
        if last is not None:
            fn = f"camF_{i}_{tag}.png"
            cv2.imwrite(fn, last)
            print(f"cam {i} {tag}: frames={n} mean={last.mean():.1f} max={int(last.max())} -> {fn}")
        else:
            print(f"cam {i} {tag}: 0 frames")
