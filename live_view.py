"""Live preview of cameras 0 and 1 side by side (MJPG/DSHOW). Press q/Esc to quit."""
import cv2

def open_cam(idx):
    cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
    if not cap.isOpened():
        return None, None
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    return cap, f"index {idx}"

caps = {}
for i in (0, 1):
    cap, name = open_cam(i)
    if cap is not None:
        caps[i] = (cap, name)
        print(f"camera {i}: opened")
    else:
        print(f"camera {i}: FAILED to open")

if not caps:
    raise SystemExit("no cameras opened")

print("Live view started. Press q or Esc in the window to quit.")
while True:
    frames = []
    for i, (cap, name) in caps.items():
        ok, fr = cap.read()
        if ok and fr is not None:
            cv2.putText(fr, name, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2)
            frames.append(fr)
        else:
            frames.append(None)
    # pad missing
    h = 480
    w = 640
    canvas = [f if f is not None else __import__("numpy").zeros((h, w, 3), dtype="uint8") for f in frames]
    while len(canvas) < 2:
        canvas.append(__import__("numpy").zeros((h, w, 3), dtype="uint8"))
    view = __import__("numpy").hstack(canvas)
    cv2.imshow("arm cameras (q to quit)", view)
    k = cv2.waitKey(1) & 0xFF
    if k in (ord("q"), 27):
        break

for cap, _ in caps.values():
    cap.release()
cv2.destroyAllWindows()
