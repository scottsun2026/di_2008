# DI2008 Data Logger and Plotter

This project provides a Python script to log data from a DI2008 data acquisition device via serial communication and generate plots of the collected data.

## Overview

The `logger_plot.py` script connects to the DI2008 device on the specified serial port, configures it for voltage and temperature measurements, logs data for 5 seconds, saves the data to a timestamped CSV file, and generates a plot showing voltage and temperature over time.

## Requirements

- Python 3.x
- `pyserial` library for serial communication
- `matplotlib` library for plotting
- DI2008 device connected to the specified serial port (`/dev/cu.usbmodem21401`)

Install dependencies:
```bash
pip install pyserial matplotlib
```

## Device Setup and Testing

Before running the main logging script, you can test and configure the DI2008 device using the provided test scripts.

### test.py

This script sends basic configuration commands (`stop`, `eol 1`, `encode 1`) to the device and reads responses to verify communication.

Run:
```bash
python3 test.py
```

### test2.py

This script performs a more complete setup and test:
- Stops any prior acquisition
- Configures readable ASCII output
- Sets up scan list for voltage (CH0) and thermocouple (CH1)
- Configures sample rate and decimation
- Starts acquisition
- Reads data for 5 seconds
- Stops acquisition

Run:
```bash
python3 test2.py
```

Use these scripts to verify device connection and configuration before running the main `logger_plot.py` script.

## Usage

1. Ensure the DI2008 device is connected to your computer.
2. Run the script:
   ```bash
   python3 logger_plot.py
   ```
3. The script will:
   - Configure the device
   - Log data for 5 seconds
   - Save data to a CSV file (e.g., `di2008_log_20260422_152618.csv`)
   - Generate a plot image (e.g., `di2008_plot_20260422_152618.png`)

## Output

- **CSV File**: Contains timestamped data with columns: `timestamp`, `voltage_ch1_V`, `tc1_C`
- **Plot Image**: A PNG file showing two subplots - voltage over time and temperature over time

Each run creates new files with unique timestamps to avoid overwriting previous data.

## Example Plot

![DI2008 Data Plot](di2008_plot_20260422_152618.png)

## Configuration

- **Serial Port**: Modify `PORT` variable if your device uses a different port
- **Logging Duration**: Change the `5` in `t_end = t_start + 5` to adjust logging time
- **Device Settings**: Adjust the `send()` commands to configure different channels or sampling rates as needed

## Notes

- The script assumes the DI2008 is configured for two channels: voltage (CH1) and thermocouple (CH2)
- Ensure the serial port is not in use by other applications
- The plot is displayed on screen after generation (requires a GUI environment)