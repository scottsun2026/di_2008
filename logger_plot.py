import serial
import time
import csv
import matplotlib.pyplot as plt

PORT = "/dev/cu.usbmodem21401"
timestamp_str = time.strftime('%Y%m%d_%H%M%S')
OUTFILE = f"di2008_log_{timestamp_str}.csv"
PLOTFILE = f"di2008_plot_{timestamp_str}.png"

# Storage for plotting
timestamps = []
voltages = []
temps = []

with serial.Serial(PORT, timeout=1) as ser, open(OUTFILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "voltage_ch1_V", "tc1_C"])

    def send(cmd, pause=0.2):
        print(f">>> {cmd}")
        ser.write((cmd + "\r").encode("ascii"))
        time.sleep(pause)

    # Configure device
    send("stop", 0.5)
    send("eol 1")
    send("encode 1")
    send("slist 0 0")        # CH1 voltage
    send("slist 1 4865")     # CH2 thermocouple
    send("srate 60")
    send("dec 1")

    ser.reset_input_buffer()
    send("start", 0.2)

    print("Logging for 5 seconds...")
    t_start = time.time()
    t_end = t_start + 5

    while time.time() < t_end:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if not line:
            continue

        print("<<<", line)
        parts = [p.strip() for p in line.split(",")]

        if len(parts) == 2:
            t_now = time.time() - t_start  # relative time

            try:
                v = float(parts[0])
                temp = float(parts[1])
            except ValueError:
                continue

            # Save CSV
            writer.writerow([t_now, v, temp])

            # Save for plotting
            timestamps.append(t_now)
            voltages.append(v)
            temps.append(temp)

    send("stop", 0.2)

print(f"Saved CSV to {OUTFILE}")


# 📈 Generate plot

plt.figure()

# Voltage subplot
plt.subplot(2, 1, 1)
plt.plot(timestamps, voltages)
plt.title("Voltage CH1")
plt.ylabel("Volts")
plt.grid(True)

# Temperature subplot
plt.subplot(2, 1, 2)
plt.plot(timestamps, temps)
plt.title("Thermocouple CH2")
plt.xlabel("Time (s)")
plt.ylabel("°C")
plt.grid(True)

plt.tight_layout()
plt.savefig(PLOTFILE)

print(f"Saved plot to {PLOTFILE}")

# Optional: show plot window
plt.show()