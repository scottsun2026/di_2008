import serial
import time

PORT = "/dev/cu.usbmodem21401"

with serial.Serial(PORT, timeout=1) as ser:
    for cmd in ["stop", "eol 1", "encode 1"]:
        print(">>>", cmd)
        ser.write((cmd + "\r").encode("ascii"))
        time.sleep(0.3)

        while True:
            line = ser.readline().decode("utf-8", errors="replace").strip()
            if not line:
                break
            print("<<<", line)

print("Done.")