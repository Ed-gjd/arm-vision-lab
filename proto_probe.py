"""Doc-compliant raw probe: send FF FF FF LEN CMD PARAMS CS (CS=~(LEN+CMD+sum(params))).

Reads raw replies for each command and prints parsed frames.
"""
import time
import serial

PORT = "COM10"
BAUD = 1000000

def frame(cmd, params=b""):
    ln = len(params) + 2
    cs = (~(ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF\xFF" + bytes([ln, cmd]) + params + bytes([cs])

def read_frames(ser, duration=0.6):
    out = []
    buf = bytearray()
    t0 = time.time()
    while time.time() - t0 < duration:
        b = ser.read(256)
        if b:
            buf.extend(b)
    # parse all frames
    i = 0
    while True:
        i = buf.find(b"\xFF\xFF", i)
        if i < 0 or i + 4 > len(buf):
            break
        ln = buf[i + 3]
        total = i + 4 + ln
        if total > len(buf):
            break
        blob = bytes(buf[i:total])
        cmd = blob[4]
        args = blob[5:total - 1]
        out.append((cmd, args.hex()))
        i = total
    return out

ser = serial.Serial(PORT, BAUD, timeout=0.2, write_timeout=0.2)
time.sleep(0.2)
ser.reset_input_buffer()

tests = [
    ("version 0x01", 0x01, b""),
    ("key 0x12", 0x12, b""),
    ("teach status 0x85", 0x85, b""),
    ("wifi status 0x41", 0x41, b""),
]
for name, cmd, params in tests:
    ser.reset_input_buffer()
    ser.write(frame(cmd, params))
    frames = read_frames(ser)
    print(f"[{name}] sent={frame(cmd, params).hex()} replies={frames}")

ser.close()
