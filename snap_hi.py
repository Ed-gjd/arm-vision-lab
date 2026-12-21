"""Capture high-res single snapshots (one camera at a time to avoid bandwidth issues)."""
import cv2

for idx in (0, 1):
    cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print(f"cam {idx}: FAILED")
        cap.release()
        continue
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    last = None
    for _ in range(20):
        ok, fr = cap.read()
        if ok and fr is not None:
            last = fr
    cap.release()
    if last is None:
        print(f"cam {idx}: no frames")
        continue
    fn = f"snaphi_{idx}.png"
    cv2.imwrite(fn, last)
    print(f"cam {idx}: {fn} {last.shape}")
