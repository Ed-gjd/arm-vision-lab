"""Re-probe cameras with warm-up: grab 30 frames per index, keep the last."""
import cv2

for i in range(4):
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print(f"index {i}: not opened")
        cap.release()
        continue
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    last = None
    ok_count = 0
    for _ in range(30):
        ok, frame = cap.read()
        if ok and frame is not None:
            last = frame
            ok_count += 1
    cap.release()
    if last is not None:
        cv2.imwrite(f"camL_{i}.png", last)
        print(f"index {i}: frames={ok_count}/30 mean={last.mean():.1f} -> camL_{i}.png")
    else:
        print(f"index {i}: opened, 0 frames")
