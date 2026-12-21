"""Release torque via emergency-stop command 0x3A stop_type=0x00, then sample 15s."""
import time
from lerobot.motors.arm.arm import armMotorsBus, build_frame

b = armMotorsBus(port="COM10", baudrate=1000000)
b.connect()
time.sleep(0.1)
r = b._send(build_frame(0xFF, 0x3A, bytes([0x00])))
print("0x3A reply:", "none" if r is None else f"cmd=0x{r[0]:02X} args={r[1].hex()}", flush=True)
time.sleep(0.5)

mn = mx = None
n = 0
last = None
t0 = time.time()
while time.time() - t0 < 15:
    try:
        pos = b.read_positions()
    except Exception:
        continue
    last = pos
    n += 1
    if mn is None:
        mn, mx = list(pos), list(pos)
    else:
        mn = [min(a, x) for a, x in zip(mn, pos)]
        mx = [max(a, x) for a, x in zip(mx, pos)]
    time.sleep(0.1)

print(f"samples={n}")
if mn is not None:
    print("range:", [a - c for a, c in zip(mx, mn)], "total:", sum(a - c for a, c in zip(mx, mn)))
    print("last:", last)
b.disconnect()
