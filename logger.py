import serial
import time
import csv

PORT = "/dev/cu.usbmodem21401"
OUTFILE = f"di2008_log_{time.strftime('%Y%m%d_%H%M%S')}.csv"

with serial.Serial(PORT, timeout=1) as ser, open(OUTFILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "voltage_ch1_V", "tc1_C"])

    def send(cmd, pause=0.2):
        print(f">>> {cmd}")
        ser.write((cmd + "\r").encode("ascii"))
        time.sleep(pause)

    send("stop", 0.5)
    send("eol 1")
    send("encode 1")
    send("slist 0 0")
    send("slist 1 4865")
    send("srate 60")
    send("dec 1")

    ser.reset_input_buffer()
    send("start", 0.2)

    print("Logging for 5 seconds...")
    t_end = time.time() + 5
    while time.time() < t_end:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if not line:
            continue
        print("<<<", line)
        parts = [p.strip() for p in line.split(",")]
        if len(parts) == 2:
            writer.writerow([time.time(), parts[0], parts[1]])

    send("stop", 0.2)

print(f"Saved to {OUTFILE}")