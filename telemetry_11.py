"""Capture telemetry from COM11 and parse 0x0B current/target."""
import struct
import time
import serial

def capture(port, dur=0.8):
    ser = serial.Serial(port, 1000000, timeout=0.2)
    time.sleep(0.1)
    ser.reset_input_buffer()
    buf = bytearray()
    t0 = time.time()
    while time.time() - t0 < dur:
        b = ser.read(512)
        if b:
            buf.extend(b)
    ser.close()
    frames = []
    i = 0
    while True:
        i = buf.find(b"\xFF\xFF", i)
        if i < 0 or i + 4 > len(buf):
            break
        ln = buf[i + 3]
        total = i + 4 + ln
        if total > len(buf):
            break
        frames.append((buf[i + 4], bytes(buf[i + 5:total - 1])))
        i = total
    return frames

for port in ("COM11",):
    fr = capture(port)
    cmds = {hex(c): sum(1 for x, _ in fr if x == c) for c in sorted({x for x, _ in fr})}
    print(port, "frames", len(fr), "cmds", cmds)
    for c, a in fr:
        if c == 0x0B and len(a) == 24:
            v = struct.unpack("<12h", a)
            print("  0x0B current=", v[:6], "target=", v[6:])
            break
