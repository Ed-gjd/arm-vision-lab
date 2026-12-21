"""Leader-only test on COM10: telemetry -> send CMD 0x62 torque off (driver cs) -> 15s sample."""
import struct
import time
import serial

def frame(cmd, params=b""):
    ln = len(params) + 2
    cs = (~(0xFF + ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF" + bytes([0xFF, ln, cmd]) + params + bytes([cs])

def read_telemetry(s, dur=0.5):
    buf = bytearray()
    t0 = time.time()
    while time.time() - t0 < dur:
        d = s.read(512)
        if d:
            buf.extend(d)
    last = None
    i = 0
    while True:
        i = buf.find(b"\xFF\xFF", i)
        if i < 0 or i + 4 > len(buf):
            break
        ln = buf[i + 3]
        total = i + 4 + ln
        if total > len(buf):
            break
        if buf[i + 4] == 0x0B and ln == 26:
            v = struct.unpack("<12h", bytes(buf[i + 5:total - 1]))
            last = (v[:6], v[6:])
        del buf[:total]
        i = 0
    return last

s = serial.Serial("COM10", 1000000, timeout=0.1)
time.sleep(0.1)
s.reset_input_buffer()
t1 = read_telemetry(s)
print("telemetry before:", t1)
s.write(frame(0x62, b"\x00"))
time.sleep(0.3)
s.reset_input_buffer()
t2 = read_telemetry(s)
print("telemetry after 0x62:", t2)

mn = mx = None
last = None
n = 0
t0 = time.time()
while time.time() - t0 < 15:
    try:
        t = read_telemetry(s, dur=0.12)
    except Exception:
        continue
    if not t:
        continue
    last = t[0]
    n += 1
    if mn is None:
        mn, mx = list(last), list(last)
    else:
        mn = [min(a, x) for a, x in zip(mn, last)]
        mx = [max(a, x) for a, x in zip(mx, last)]
print("samples", n)
if mn:
    print("range", [a - b for a, b in zip(mx, mn)], "sum", sum(a - b for a, b in zip(mx, mn)))
    print("last", last)
s.close()
