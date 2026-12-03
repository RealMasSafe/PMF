import asyncio
from bleak import BleakScanner
import time


async def get_devices(timeout: float = 5.0):
    devices = await BleakScanner.discover(timeout=timeout)
    return devices

device_searchterm = "Kantuta"


async def main():
    while True:
        results = await BleakScanner.discover(timeout=2.0, return_adv=True)
        for device, adv in results.values():
            if device.name and device_searchterm in device.name:
                print(f"{device.name}: {adv.rssi} dBm")

if __name__ == "__main__":
    asyncio.run(main())