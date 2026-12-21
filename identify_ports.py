"""Identify which COM port is the leader by sampling joint positions (read-only).

Move the LEADER arm gently by hand during the sampling window.
No torque commands are sent; nothing is driven.
"""
import time
from lerobot.motors.arm import armMotorsBus

PORTS = ["COM10", "COM11"]
DURATION = 25.0

buses = {}
for p in PORTS:
    b = armMotorsBus(port=p, baudrate=1000000)
    b.connect()
    try:
        pos = b.read_positions()
        print(f"{p}: first read OK -> {pos}")
    except Exception as e:
        print(f"{p}: first read FAILED -> {e!r}")
    buses[p] = b

stats = {p: {"min": None, "max": None, "n": 0} for p in PORTS}
t0 = time.time()
while time.time() - t0 < DURATION:
    for p, b in buses.items():
        try:
            pos = b.read_positions()
        except Exception:
            continue
        s = stats[p]
        s["n"] += 1
        if s["min"] is None:
            s["min"] = list(pos); s["max"] = list(pos)
        else:
            s["min"] = [min(a, x) for a, x in zip(s["min"], pos)]
            s["max"] = [max(a, x) for a, x in zip(s["max"], pos)]
    time.sleep(0.25)

print("\n--- motion summary (max-min per joint) ---")
for p, s in stats.items():
    if s["min"] is None:
        print(f"{p}: no successful reads ({s['n']})")
        continue
    rng = [mx - mn for mn, mx in zip(s["min"], s["max"])]
    print(f"{p}: samples={s['n']} joint_range={rng} total_range={sum(rng)}")

for b in buses.values():
    b.disconnect()
