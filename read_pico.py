from pywizlight import wizlight
import asyncio
import csv
import time
import os
from datetime import datetime

CSV_PATH = "data/readings.csv"

async def log_power():
    plug = wizlight("172.20.10.4")

    file_exists = os.path.isfile(CSV_PATH)

    with open(CSV_PATH, "a", newline="") as f:
        writer = csv.writer(f)

        # Write header if file is new
        if not file_exists:
            writer.writerow(["timestamp", "power_watts"])

        # Loop forever
        while True:
            power = await plug.get_power()
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print(f"{time.strftime('%H:%M:%S')}  {power:.3f} W")
            writer.writerow([timestamp, power])
            f.flush()

            await asyncio.sleep(10)  # log every 10 seconds

asyncio.run(log_power())
