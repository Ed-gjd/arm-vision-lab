"""20s: track COM11 (bus reads) and COM10 (stream current) motion ranges."""
import struct
import time
import serial
from lerobot.motors.arm.arm import armMotorsBus

b11 = armMotorsBus(port="COM11", baudrate=1000000)
b11.connect()
s10 = serial.Serial("COM10", 1000000, timeout=0.05)
time.sleep(0.1)
s10.reset_input_buffer()

p11min = p11max = None
p10min = p10max = None
buf = bytearray()
last10 = None
n11 = 0
t0 = time.time()
while time.time() - t0 < 20:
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
    if last10 is not None:
        p10min = list(last10) if p10min is None else [min(a, x) for a, x in zip(p10min, last10)]
        p10max = list(last10) if p10max is None else [max(a, x) for a, x in zip(p10max, last10)]
    try:
        p11 = b11.read_positions()
        n11 += 1
        p11min = list(p11) if p11min is None else [min(a, x) for a, x in zip(p11min, p11)]
        p11max = list(p11) if p11max is None else [max(a, x) for a, x in zip(p11max, p11)]
    except Exception:
        pass

def rng(mn, mx):
    if mn is None:
        return None
    r = [a - b for a, b in zip(mx, mn)]
    return r, sum(r)

print("n11", n11)
print("COM11 range:", rng(p11min, p11max))
print("COM10 range:", rng(p10min, p10max))
b11.disconnect()
s10.close()
