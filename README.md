# second-life-ev-battery-evaluator
AI and IoT-based battery health prediction using ESP32, Python and Random Forest.
## Key Features
* **Real-Time Telemetry:** Streams live voltage, current, and temperature readings from an ESP32 over local Wi-Fi to a browser-based dashboard.
* **Second-Life Application Classification:** Evaluates cell viability across 10 real-world deployment profiles using voltage and thermal threshold logic:
  1. Solar Energy Storage
  2. Home Backup Power
  3. Telecom Tower Backup
  4. Industrial Grid Support
  5. Wind Energy Storage
  6. Smart Streetlights
  7. Light Utility Vehicles
  8. Agricultural Equipment
  9. EV Charging Stations
  10. Commercial Peak Shaving
* **Hardware-Validated Sensing:** Verified sensor responsiveness and thermal drift bounds through controlled hot/cold stress testing on the DHT11 module.

## Hardware & Tech Stack
* **Microcontroller:** ESP32 Dev Module
* **Sensors & Testbed:** 0–25V Voltage Divider Sensor, DHT11 Temperature Sensor, 9V Hi-Watt Battery
* **Firmware:** C/C++ (Arduino IDE)
* **Backend & Analysis:** Python 3 (CLI evaluation script)
* **Frontend:** HTML/CSS (ESP32 hosted web server)

## Project Structure
```text
├── firmware/
│   └── esp32_battery_monitor.ino    # ESP32 Wi-Fi server & sensor polling code
├── evaluator/
│   └── battery_evaluator.py         # Python 10-profile classification script
├── docs/
│   └── dashboard_screenshot.png     # Live web dashboard & hardware setup photo
└── README.md
