"""Send CMD 96 (0x60) read-position to both ports; show parsed replies and text lines."""
import struct
import time
import serial

def frame(cmd, params=b""):
    ln = len(params) + 2
    cs = (~(0xFF + ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF" + bytes([0xFF, ln, cmd]) + params + bytes([cs])

for port in ("COM10", "COM11"):
    s = serial.Serial(port, 1000000, timeout=0.2)
    time.sleep(0.1)
    s.reset_input_buffer()
    s.write(frame(0x60))
    buf = bytearray()
    t0 = time.time()
    while time.time() - t0 < 0.8:
        d = s.read(1024)
        if d:
            buf.extend(d)
    s.close()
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
        frames.append((buf[i + 4], bytes(buf[i + 5:total - 1]).hex()))
        i = total
    text = bytes(b for b in buf if 32 <= b < 127).decode(errors="ignore")
    print(port, "frames:", frames[:5])
    print(port, "text:", text[:160].replace("\n", " | "))
