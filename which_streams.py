"""Check which port streams 0x0B telemetry (1s each)."""
import time
import serial

for port in ("COM10", "COM11"):
    try:
        s = serial.Serial(port, 1000000, timeout=0.1)
    except Exception as e:
        print(port, "open fail", e)
        continue
    time.sleep(0.1)
    s.reset_input_buffer()
    buf = bytearray()
    t0 = time.time()
    while time.time() - t0 < 1.0:
        d = s.read(512)
        if d:
            buf.extend(d)
    s.close()
    cmds = []
    i = 0
    while True:
        i = buf.find(b"\xFF\xFF", i)
        if i < 0 or i + 4 > len(buf):
            break
        ln = buf[i + 3]
        total = i + 4 + ln
        if total > len(buf):
            break
        cmds.append(buf[i + 4])
        i = total
    from collections import Counter
    print(port, "bytes", len(buf), "cmds", {hex(k): v for k, v in Counter(cmds).items()})
