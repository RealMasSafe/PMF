import asyncio
from bleak import BleakScanner, BleakClient
import time


device_searchterm = "Kantuta"


async def main():
    
    results = await BleakScanner.discover(timeout=2.0, return_adv=True)
    for device, adv in results.values():
        if device.name and device_searchterm in device.name:
            print(f"{device.name}: {adv.rssi} dBm")

if __name__ == "__main__":
    asyncio.run(main())