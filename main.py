import random
import time
import pandas as pd
from datetime import datetime

data = []

def classify_air(aqi):
    if aqi < 100:
        return "GOOD"
    elif aqi < 200:
        return "MODERATE"
    elif aqi < 300:
        return "POOR"
    else:
        return "HAZARDOUS"

print("IoT Air Quality Simulation Started...\n")

while True:
    # 🔹 Simulated sensor values
    aqi = random.randint(50, 400)
    temp = random.randint(20, 40)
    humidity = random.randint(30, 90)

    status = classify_air(aqi)

    alert = "NO"
    if status == "HAZARDOUS":
        alert = "YES"

    row = {
        "Time": datetime.now(),
        "AQI": aqi,
        "Temperature": temp,
        "Humidity": humidity,
        "Status": status,
        "Alert": alert
    }

    data.append(row)

    df = pd.DataFrame(data)
    df.to_csv("data/air_quality_log.csv", index=False)

    print(row)

    time.sleep(3)