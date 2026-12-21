"""Try to free the leader: stop action(0x31), disable sync(0x84), stop teach(0x81), torque off(0x62 both checksums).

Prints the 0x0B telemetry (6 current + 6 target angles) before and after.
"""
import struct
import time
import serial

PORT, BAUD = "COM10", 1000000

def frame_doc(cmd, params=b""):
    ln = len(params) + 2
    cs = (~(ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF\xFF" + bytes([ln, cmd]) + params + bytes([cs])

def frame_drv(cmd, params=b""):
    # LeRobot driver style: checksum includes the 0xFF device id
    ln = len(params) + 2
    cs = (~(0xFF + ln + cmd + sum(params))) & 0xFF
    return b"\xFF\xFF" + bytes([0xFF, ln, cmd]) + params + bytes([cs])

def sample(ser, dur=0.8):
    buf = bytearray()
    t0 = time.time()
    while time.time() - t0 < dur:
        b = ser.read(512)
        if b:
            buf.extend(b)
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
        cmd = buf[i + 4]
        args = bytes(buf[i + 5:total - 1])
        frames.append((cmd, args))
        i = total
    return frames

def show(frames):
    n0b = 0
    for cmd, args in frames:
        if cmd == 0x0B and len(args) == 24:
            v = struct.unpack("<12h", args)
            if n0b < 3:
                print(f"  0x0B current={v[:6]} target={v[6:]} diff={[t-c for c,t in zip(v[:6],v[6:])]}")
            n0b += 1
    print(f"  total frames={len(frames)}, cmd counts:", {hex(c): sum(1 for x,_ in frames if x==c) for c in sorted({x for x,_ in frames})})

ser = serial.Serial(PORT, BAUD, timeout=0.2, write_timeout=0.2)
time.sleep(0.2)
ser.reset_input_buffer()

print("BEFORE:")
show(sample(ser))

print("SEND 0x31 stop-action (doc cs)")
ser.write(frame_doc(0x31)); time.sleep(0.15)
print("SEND 0x84 00 disable-sync (doc cs)")
ser.write(frame_doc(0x84, b"\x00")); time.sleep(0.15)
print("SEND 0x81 stop-teach (doc cs)")
ser.write(frame_doc(0x81)); time.sleep(0.15)
print("SEND 0x62 00 torque-off (driver cs)")
ser.write(frame_drv(0x62, b"\x00")); time.sleep(0.15)
print("SEND 0x62 00 torque-off (doc cs)")
ser.write(frame_doc(0x62, b"\x00")); time.sleep(0.2)

print("AFTER:")
show(sample(ser))
ser.close()
