"""Live-print leader current angles (0x0B) for 15s so we can see if hand motion registers."""
import struct
import time
import serial

ser = serial.Serial("COM10", 1000000, timeout=0.2)
time.sleep(0.1)
ser.reset_input_buffer()
buf = bytearray()
t0 = time.time()
last = None
while time.time() - t0 < 15:
    b = ser.read(512)
    if not b:
        continue
    buf.extend(b)
    while True:
        i = buf.find(b"\xFF\xFF")
        if i < 0 or i + 4 > len(buf):
            break
        ln = buf[i + 3]
        total = i + 4 + ln
        if total > len(buf):
            break
        cmd = buf[i + 4]
        args = bytes(buf[i + 5:total - 1])
        del buf[:total]
        if cmd == 0x0B and len(args) == 24:
            v = struct.unpack("<12h", args)
            cur = v[:6]
            if cur != last:
                print(f"t={time.time()-t0:5.1f}s current={cur} target={v[6:]}", flush=True)
                last = cur
ser.close()
