"""Capture a snapshot from both cameras at 320x240 MJPG to snap_0/1.png."""
import cv2

for idx in (0, 1):
    cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print(f"cam {idx}: FAILED")
        cap.release()
        continue
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
    last = None
    for _ in range(15):
        ok, fr = cap.read()
        if ok and fr is not None:
            last = fr
    cap.release()
    if last is None:
        print(f"cam {idx}: no frames")
        continue
    fn = f"snap_{idx}.png"
    cv2.imwrite(fn, last)
    print(f"cam {idx}: saved {fn} shape={last.shape} mean={last.mean():.1f}")
