import serial
import time

PORT = "/dev/cu.usbmodem21401"

ser = serial.Serial(PORT, timeout=1)

def send(cmd: str, pause: float = 0.2):
    print(f">>> {cmd}")
    ser.write((cmd + "\r").encode("ascii"))
    time.sleep(pause)

def read_some(seconds: float = 2.0):
    end = time.time() + seconds
    while time.time() < end:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if line:
            print(f"<<< {line}")

try:
    # Stop any prior acquisition
    send("stop", 0.5)

    # Configure readable ASCII output
    send("eol 1")
    send("encode 1")

    # Example scan list
    # Channel 0 = voltage
    # Channel 1 = thermocouple (example from DATAQ sample style)
    send("slist 0 0")
    send("slist 1 4865")

    # Sample rate / decimation
    send("srate 60")
    send("dec 1")

    # Clear old data
    ser.reset_input_buffer()

    # Start acquisition
    send("start", 0.2)

    print("Reading data for 5 seconds...")
    read_some(5)

    send("stop", 0.2)

finally:
    ser.close()
    print("Serial port closed.")