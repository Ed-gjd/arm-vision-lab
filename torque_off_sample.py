"""Disable torque on COM10 (leader), then sample positions 20s while user backdrives it."""
import time
from lerobot.motors.arm.arm import armMotorsBus

b = armMotorsBus(port="COM10", baudrate=1000000)
b.connect()
time.sleep(0.1)
b.set_torque(False)
print("torque OFF sent; move the leader now", flush=True)

mn = mx = None
n = 0
t0 = time.time()
while time.time() - t0 < 20:
    try:
        pos = b.read_positions()
    except Exception:
        continue
    n += 1
    if mn is None:
        mn, mx = list(pos), list(pos)
    else:
        mn = [min(a, x) for a, x in zip(mn, pos)]
        mx = [max(a, x) for a, x in zip(mx, pos)]
    time.sleep(0.15)

print(f"samples={n}")
if mn is not None:
    print("range:", [a - b_ for a, b_ in zip(mx, mn)], "total:", sum(a - b_ for a, b_ in zip(mx, mn)))
    print("last:", pos)
b.disconnect()
