"""Read-only native probes: version (0x01), angles (0x3C), servo voltage/temp (0x3E)."""
import struct
import time
from lerobot.motors.arm.arm import armMotorsBus, build_frame

def query(b, cmd, args=b"", t=0.4):
    frame = build_frame(0xFF, cmd, args)
    r = b._send(frame, reply_timeout=t)
    return r

for port in ["COM10", "COM11"]:
    print(f"===== {port} =====")
    b = armMotorsBus(port=port, baudrate=1000000)
    b.connect()
    time.sleep(0.2)

    r = query(b, 0x01)
    if r is None:
        print("  version: no reply")
    else:
        cmd, args = r
        print("  version:", "v" + ".".join(map(str, args[:3])) if len(args) >= 3 else f"short {args.hex()}")

    r = query(b, 0x3C)
    if r is None:
        print("  angles 0x3C: no reply")
    else:
        cmd, args = r
        if len(args) >= 12:
            ang = struct.unpack_from("<6h", args, 0)
            print("  angles 0x3C:", ang, "(0.1deg)")
        else:
            print("  angles 0x3C: short reply", args.hex())

    for sid in (1,):
        r = query(b, 0x3E, bytes([sid]))
        if r is None:
            print(f"  status 0x3E servo{sid}: no reply")
        else:
            cmd, args = r
            if len(args) >= 5:
                volt_mv = struct.unpack_from("<H", args, 1)[0]
                temp = args[3]
                err = args[4]
                print(f"  status 0x3E servo{sid}: {volt_mv/1000:.2f} V, {temp} C, err={err}")
            else:
                print(f"  status 0x3E servo{sid}: short reply {args.hex()}")

    b.disconnect()
