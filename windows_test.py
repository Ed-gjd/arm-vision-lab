"""30s role test: 0-10 move arm A, 10-20 move arm B, 20-30 rest. Per-port per-window ranges."""
import struct
import time
import serial
from lerobot.motors.arm.arm import armMotorsBus

LABELS = ["A(0-10s)", "B(10-20s)", "rest(20-30s)"]
stats = {"COM10": [{"min": None, "max": None} for _ in range(3)],
         "COM11": [{"min": None, "max": None} for _ in range(3)]}

def update(port, w, vec):
    st = stats[port][w]
    st["min"] = list(vec) if st["min"] is None else [min(a, x) for a, x in zip(st["min"], vec)]
    st["max"] = list(vec) if st["max"] is None else [max(a, x) for a, x in zip(st["max"], vec)]

b11 = armMotorsBus(port="COM11", baudrate=1000000)
b11.connect()
s10 = serial.Serial("COM10", 1000000, timeout=0.05)
time.sleep(0.1)
s10.reset_input_buffer()

buf = bytearray()
last10 = None
t0 = time.time()
while time.time() - t0 < 30:
    elapsed = time.time() - t0
    w = 0 if elapsed < 10 else (1 if elapsed < 20 else 2)
    d = s10.read(512)
    if d:
        buf.extend(d)
    while True:
        i = buf.find(b"\xFF\xFF")
        if i < 0 or i + 4 > len(buf):
            break
        ln = buf[i + 3]
        total = i + 4 + ln
        if total > len(buf):
            break
        if buf[i + 4] == 0x0B and ln == 26:
            v = struct.unpack("<12h", bytes(buf[i + 5:total - 1]))
            last10 = v[:6]
        del buf[:total]
    try:
        p11 = b11.read_positions()
        update("COM11", w, p11)
    except Exception:
        pass
    if last10 is not None:
        update("COM10", w, last10)

for port in ("COM10", "COM11"):
    print("==", port)
    for i, label in enumerate(LABELS):
        st = stats[port][i]
        if st["min"] is None:
            print("  ", label, "no data")
        else:
            r = [mx - mn for mn, mx in zip(st["min"], st["max"])]
            print("  ", label, "range", r, "sum", sum(abs(x) for x in r))
b11.disconnect()
s10.close()
