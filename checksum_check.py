"""Capture one raw 0x0B frame and test which checksum convention the firmware uses."""
import time
import serial

ser = serial.Serial("COM10", 1000000, timeout=0.2)
time.sleep(0.1)
ser.reset_input_buffer()
buf = bytearray()
t0 = time.time()
while time.time() - t0 < 1.0:
    b = ser.read(512)
    if b:
        buf.extend(b)
ser.close()

i = buf.find(b"\xFF\xFF")
while i >= 0:
    ln = buf[i + 3]
    total = i + 4 + ln
    if total <= len(buf):
        blob = bytes(buf[i:total])
        cmd = blob[4]
        body = blob[2:total - 1]  # id..params
        cs_actual = blob[-1]
        doc = (~(ln + cmd + sum(blob[5:-1]))) & 0xFF
        drv = (~(0xFF + ln + cmd + sum(blob[5:-1]))) & 0xFF
        short = (~sum(blob[2:5])) & 0xFF
        print(f"cmd=0x{cmd:02X} len={ln} cs=0x{cs_actual:02X} doc=0x{doc:02X} drv=0x{drv:02X} short=0x{short:02X}")
        print("  raw:", blob.hex())
        if cmd == 0x0B:
            break
    i = buf.find(b"\xFF\xFF", i + 2)
