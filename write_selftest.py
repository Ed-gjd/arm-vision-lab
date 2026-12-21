"""Safe write test on COM10: send CMD 97 (0x61) writing back current positions via one serial handle."""
import struct
import time
import serial

def frame(cmd, params=b""):
    ln = len(params) + 2
    cs = (~(0xFF + ln + cmd + sum(params))) & 0xFF  # firmware-verified checksum (includes 0xFF id)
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
print("before: current=", t1[0], "target=", t1[1])

params = b"".join(struct.pack("<h", int(p)) for p in t1[0])
s.reset_input_buffer()
s.write(frame(0x61, params))
time.sleep(0.5)

s.reset_input_buffer()
t2 = read_telemetry(s)
s.close()
print("after : current=", t2[0], "target=", t2[1])
print("target_matches_current:", all(abs(a - c) <= 3 for a, c in zip(t2[0], t2[1])))
