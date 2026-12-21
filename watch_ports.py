"""Watch CH340 COM port set for 35s; log additions/removals with timestamps."""
import time
from serial.tools import list_ports

def ch340():
    return {p.device for p in list_ports.comports() if "CH340" in (p.description or "")}

print("start, ch340 =", sorted(ch340()), flush=True)
prev = ch340()
t0 = time.time()
while time.time() - t0 < 35:
    cur = ch340()
    if cur != prev:
        added = cur - prev
        removed = prev - cur
        print(f"t={time.time()-t0:5.1f}s  now={sorted(cur)}  +{sorted(added)} -{sorted(removed)}", flush=True)
        prev = cur
    time.sleep(0.2)
print("end, ch340 =", sorted(ch340()), flush=True)
