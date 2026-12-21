"""Compare COM10 telemetry target vs COM11 measured positions (3 rounds)."""
import struct
import time
import serial
from lerobot.motors.arm.arm import armMotorsBus

def com10_targets(ser, dur=0.6):
    buf = bytearray()
    t0 = time.time()
    while time.time() - t0 < dur:
        b = ser.read(512)
        if b:
            buf.extend(b)
    i = 0
    last = None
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
        i = total
    return last

s10 = serial.Serial("COM10", 1000000, timeout=0.2)
b11 = armMotorsBus(port="COM11", baudrate=1000000)
b11.connect()
time.sleep(0.1)
for r in range(3):
    t = com10_targets(s10)
    p11 = b11.read_positions()
    print(f"round{r}: COM10 current={t[0]} target={t[1]}")
    print(f"        COM11 pos    ={p11}")
    time.sleep(0.3)
b11.disconnect()
s10.close()
