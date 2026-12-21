"""Bounded liveness check: open with write_timeout, send CMD 96, report reply bytes."""
import serial

def frame(cmd, params=b""):
    ln = len(params) + 2
    cs = (~(0xFF + ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF" + bytes([0xFF, ln, cmd]) + params + bytes([cs])

for port in ("COM10", "COM11"):
    try:
        s = serial.Serial(port, 1000000, timeout=0.2, write_timeout=0.5)
    except Exception as e:
        print(port, "OPEN FAIL", str(e)[:80])
        continue
    try:
        s.reset_input_buffer()
        s.write(frame(0x60))
        data = s.read(256)
        print(port, "reply bytes:", len(data), data.hex()[:80])
    except Exception as e:
        print(port, "IO FAIL", type(e).__name__, str(e)[:80])
    finally:
        s.close()
