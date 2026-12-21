"""Send CMD 98 (0x62) torque-off to the leader (COM10) with both checksum styles."""
import time
import serial

def frame(cs_mode, cmd, params=b""):
    ln = len(params) + 2
    base = 0xFF if cs_mode == "drv" else 0
    cs = (~(base + ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF" + bytes([0xFF, ln, cmd]) + params + bytes([cs])

s = serial.Serial("COM10", 1000000, timeout=0.2)
time.sleep(0.1)
s.write(frame("drv", 0x62, b"\x00"))
time.sleep(0.15)
s.write(frame("doc", 0x62, b"\x00"))
time.sleep(0.15)
s.close()
print("torque-off sent")
