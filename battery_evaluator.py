import os
import time
import requests
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Updated ESP32 IP Address
ESP32_IP = "10.25.13.182"
DATA_URL = f"http://{ESP32_IP}/data"

# Train the Random Forest Model on Battery Behaviour Profiles
X_train = np.array([
    [8.6, 210, 31.5, 1.2, 95.0, 90],
    [8.3, 220, 32.0, 1.6, 92.0, 85],
    [8.0, 225, 32.1, 2.5, 89.0, 80],
    [7.6, 190, 32.8, 2.7, 84.0, 72],
    [7.1, 160, 33.5, 3.2, 78.0, 60],
    [6.6, 120, 34.0, 4.2, 73.0, 50],
    [6.1, 250, 36.0, 4.8, 67.0, 45],
    [5.3, 350, 46.5, 5.8, 58.0, 35]
])
y_train = np.array([4, 4, 3, 3, 2, 1, 1, 0])

rf_model = RandomForestClassifier(n_estimators=30, max_depth=4, random_state=42)
rf_model.fit(X_train, y_train)

APPLICATIONS = [
    (1,  "Solar Energy Storage",               "Stores solar panel electricity",          "Reduced capacity, passes safety",    2),
    (2,  "Home Backup Power",                  "Household power outage backup",           "Tested, safe, sufficient capacity",  2),
    (3,  "Telecom Tower Backup",               "Mobile network tower backup",             "Reliable performance & safety",      3),
    (4,  "Industrial Energy Storage",          "Factory electricity demand management",   "Stationary storage requirements",    3),
    (5,  "Wind Energy Storage",                "Stores wind turbine energy",              "Suitable power and capacity",        3),
    (6,  "Streetlight Energy Storage",         "Daytime solar store for night lights",    "Suitable capacity, verified safety", 2),
    (7,  "Electric Utility Vehicles",          "Warehouse trolley / low-speed vehicle",   "Delivers high power, passes safety", 4),
    (8,  "Agricultural Energy Storage",        "Solar-powered irrigation pump systems",   "Delivers suitable pump load power",  3),
    (9,  "EV Charging Station Energy Storage", "Peak demand EV charging station support", "High-power qualified battery",       4),
    (10, "Commercial Building Energy Storage", "Office/shop electricity management",      "Meets building load requirements",   3),
]

while True:
    try:
        response = requests.get(DATA_URL, timeout=3)
        d = response.json()

        v     = float(d.get("v", 0.0))
        i     = float(d.get("i", 0.0))
        t     = float(d.get("t", 0.0))
        rint  = float(d.get("rint", 2.5))
        vstab = float(d.get("vstab", 89.0))
        soh   = int(d.get("soh", 80))

        features = np.array([[v, i, t, rint, vstab, soh]])
        rf_tier = int(rf_model.predict(features)[0])

        if v <= 1.0:
            tier = 0
            rule_msg = "BATTERY DISCONNECTED -> Connect battery to start testing."
        elif t <= 0.0:
            tier = 1
            rule_msg = "SENSOR CHECK: DHT11 temperature sensor not detected on GPIO 4 -> Check 4.7k resistor."
        elif t > 45.0 or (v < 5.5 and i > 400):
            tier = 0
            rule_msg = "CRITICAL: Overheating or suspected short circuit -> DO NOT REUSE DIRECTLY!"
        elif vstab < 72.0:
            tier = 1
            rule_msg = "WARNING: Voltage imbalance detected -> Battery diagnosis required."
        elif rint > 3.8:
            tier = 1
            rule_msg = "WARNING: High internal resistance detected -> Detailed testing required."
        else:
            tier = max(2, rf_tier)
            rule_msg = "SAFE PASS: Reduced capacity alone does not guarantee safety (Safety Verified)."

        os.system("cls")
        print("=" * 96)
        print("                     SECOND-LIFE EV BATTERY EVALUATOR                         ")
        print("=" * 96)
        print(f" LIVE TELEMETRY : Voltage: {v:.2f} V | Current: {i:.0f} mA | SoH: {soh}% | R_int: {rint:.2f} Ohm | V_Stab: {vstab:.1f}% | Temp: {t:.1f} C")
        print("-" * 96)
        print(" MANDATORY BATTERY SAFETY & DIAGNOSTIC RULES:")
        print("  1. Voltage Imbalance Detected      -> Requires dedicated battery diagnosis.")
        print("  2. High Internal Resistance        -> Requires detailed load testing.")
        print("  3. Overheating / Swelling / Short  -> Must NOT be directly reused for any application.")
        print("  4. Reduced Capacity Alone          -> Does not automatically mean the battery is safe.")
        print("-" * 96)
        print(f" {'No.':<3} | {'Application':<34} | {'Primary Use Case':<39} | {'Status':<10}")
        print("-" * 96)

        suitable_list = []
        for num, name, use_case, cond, min_tier in APPLICATIONS:
            if tier >= min_tier:
                status = "SUITABLE"
                suitable_list.append(f"#{num} {name.split()[0]}")
            else:
                status = "NOT MET"
            print(f" {num:<3} | {name:<34} | {use_case:<39} | [{status}]")

        print("-" * 96)
        print(f" DIAGNOSTIC RESULT : {rule_msg}")
        print(f" AI RECOMMENDED    : {', '.join(suitable_list) if suitable_list else 'None (Check Safety/Diagnosis)'}")
        print("=" * 96)

    except Exception as e:
        print(f"[Waiting for ESP32 at {DATA_URL} ...] ({e})")

    time.sleep(3)
