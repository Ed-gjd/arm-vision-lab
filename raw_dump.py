"""Dump raw bytes from both ports for 2s each."""
import time
import serial

for port in ("COM10", "COM11"):
    try:
        s = serial.Serial(port, 1000000, timeout=0.2)
    except Exception as e:
        print(port, "open fail", e)
        continue
    time.sleep(0.2)
    s.reset_input_buffer()
    chunks = []
    t0 = time.time()
    while time.time() - t0 < 2.0:
        d = s.read(1024)
        if d:
            chunks.append(d)
    s.close()
    data = b"".join(chunks)
    print(f"{port}: {len(data)} bytes -> {data[:120].hex()}")
