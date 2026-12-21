"""Release torque on ALL leader servos via CMD 0x5D (broadcast 0xFE), then sample 20s."""
import time
from lerobot.motors.arm.arm import armMotorsBus, build_frame

b = armMotorsBus(port="COM10", baudrate=1000000)
b.connect()
time.sleep(0.1)
r = b._send(build_frame(0xFF, 0x5D, bytes([0xFE])))
print("0x5D reply:", "none" if r is None else f"cmd={r[0]} args={r[1].hex()}", flush=True)
time.sleep(0.3)

mn = mx = None
n = 0
last = None
t0 = time.time()
while time.time() - t0 < 20:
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
    time.sleep(0.15)

print(f"samples={n}")
if mn is not None:
    print("range:", [a - c for a, c in zip(mx, mn)], "total:", sum(a - c for a, c in zip(mx, mn)))
    print("last:", last)
b.disconnect()
