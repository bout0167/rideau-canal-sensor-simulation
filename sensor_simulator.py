
import asyncio
import json
import os
import random
from datetime import datetime, timezone

from dotenv import load_dotenv
from azure.iot.device.aio import IoTHubDeviceClient

load_dotenv()

SENSORS = {
    "DowsLake": os.getenv("DOWS_LAKE_CONNECTION_STRING"),
    "FifthAvenue": os.getenv("FIFTH_AVENUE_CONNECTION_STRING"),
    "NAC": os.getenv("NAC_CONNECTION_STRING"),
}


def generate_reading(location):
    return {
        "location": location,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThicknessCm": round(random.uniform(25, 40), 1),
        "surfaceTemperatureC": round(random.uniform(-8, 1), 1),
        "snowAccumulationCm": round(random.uniform(0, 10), 1),
        "externalTemperatureC": round(random.uniform(-20, 2), 1)
    }


async def main():
    clients = {}

    try:
        for location, connection_string in SENSORS.items():
            if not connection_string:
                raise ValueError(f"Missing connection string for {location}")

            client = IoTHubDeviceClient.create_from_connection_string(
                connection_string
            )
            await client.connect()
            clients[location] = client
            print(f"{location} connected!")

        print("\nSending sensor readings every 10 seconds...\n")

        while True:
            for location, client in clients.items():
                reading = generate_reading(location)

                message = json.dumps(reading)
                await client.send_message(message)

                print(f"Sent: {message}")

            await asyncio.sleep(10)

    except KeyboardInterrupt:
        print("\nStopping simulator...")

    finally:
        for client in clients.values():
            await client.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
