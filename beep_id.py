"""Buzz pattern to identify ports: COM10 = 2 beeps + red LED; COM11 = 3 beeps + blue LED."""
import time
import serial

def frame(cmd, params=b""):
    ln = len(params) + 2
    cs = (~(0xFF + ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF" + bytes([0xFF, ln, cmd]) + params + bytes([cs])

def send(port, blob, n=1, gap=0.4):
    s = serial.Serial(port, 1000000, timeout=0.2)
    time.sleep(0.1)
    for _ in range(n):
        s.write(blob)
        time.sleep(gap)
    s.close()

RED = frame(0x11, bytes([0x01, 0xFF, 0x00, 0x00]))
BLUE = frame(0x11, bytes([0x01, 0x00, 0x00, 0xFF]))
BEEP = frame(0x10, bytes([0x01, 0xF4, 0x01]))  # 500 ms

print("COM10: red LED + 2 beeps")
try:
    send("COM10", RED); send("COM10", BEEP, n=2)
except Exception as e:
    print("COM10 err", e)
time.sleep(1.0)
print("COM11: blue LED + 3 beeps")
try:
    send("COM11", BLUE); send("COM11", BEEP, n=3)
except Exception as e:
    print("COM11 err", e)
print("done")
