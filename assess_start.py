"""Assess startup jump: leader current -> mapped target vs follower current."""
import struct
import time
import serial
from lerobot.motors.arm.arm import armMotorsBus
from lerobot.motors.arm.arm import map_leader_to_follower

def leader_current(s, dur=0.4):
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
            last = list(v[:6])
        del buf[:total]
        i = 0
    return last

s = serial.Serial("COM10", 1000000, timeout=0.1)
b = armMotorsBus(port="COM11", baudrate=1000000)
b.connect()
time.sleep(0.1)

lead = leader_current(s)
foll = b.read_positions()
print("leader current:", lead)
print("follower current:", foll)
if lead:
    tgt = map_leader_to_follower(lead)
    print("mapped target:", tgt)
    print("diff:", [t - f for t, f in zip(tgt, foll)])
b.disconnect()
s.close()
