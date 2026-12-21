import serial
for p in ("COM10", "COM11"):
    try:
        s = serial.Serial(p, 1000000, timeout=0.1)
        s.close()
        print(p, "OPEN OK")
    except Exception as e:
        print(p, "FAIL", type(e).__name__, str(e)[:80])
