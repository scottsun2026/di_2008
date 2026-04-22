import serial
import time

PORT = "/dev/cu.usbmodem21401"

with serial.Serial(PORT, timeout=1) as ser:
    def send(cmd: str, pause: float = 0.3):
        print(f">>> {cmd}")
        ser.write((cmd + "\r").encode("ascii"))
        time.sleep(pause)

    send("stop", 0.5)
    send("eol 1")
    send("encode 1")

    # Thermocouple-only test
    # 4865 is the TC scan-list code that already worked in your earlier script
    send("slist 0 4865")

    send("srate 5")
    send("dec 1")

    ser.reset_input_buffer()
    send("start", 0.2)

    print("Reading thermocouple for 10 seconds...")
    end_time = time.time() + 10

    while time.time() < end_time:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if line:
            print(f"<<< {line}")

    send("stop", 0.2)

print("Serial port closed.")