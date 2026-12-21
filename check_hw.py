"""arm hardware probe: list COM ports and probe OpenCV camera indices 0-7."""
from serial.tools import list_ports
import cv2

print("== COM ports ==")
ports = sorted(list_ports.comports(), key=lambda p: p.device)
if not ports:
    print("(none)")
for p in ports:
    print(f"{p.device} | {p.description} | {p.hwid}")

print("== Cameras ==")
found = 0
for i in range(8):
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    if not cap.isOpened():
        cap.release()
        continue
    ok, frame = cap.read()
    if ok and frame is not None:
        h, w = frame.shape[:2]
        print(f"index {i}: OPENED {w}x{h} mean={frame.mean():.1f} -> cam_{i}.png")
        cv2.imwrite(f"cam_{i}.png", frame)
        found += 1
    else:
        print(f"index {i}: opened but no frame")
    cap.release()
print(f"usable cameras: {found}")
