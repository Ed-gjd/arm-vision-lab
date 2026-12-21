"""Query firmware version (CMD 0x01) on both CH340 ports. Read-only."""
import time
from lerobot.motors.arm.arm import armMotorsBus, build_frame

for port in ["COM10", "COM11"]:
    b = armMotorsBus(port=port, baudrate=1000000)
    b.connect()
    time.sleep(0.2)
    r = b._send(build_frame(0xFF, 0x01))
    if r is None:
        print(f"{port}: no reply to CMD 0x01")
    else:
        cmd, args = r
        print(f"{port}: cmd={cmd} args={args.hex()} -> v{'.'.join(str(x) for x in args[:3]) if len(args) >= 3 else '?'}")
    b.disconnect()
