import asyncio
from bleak import BleakScanner


async def get_devices(timeout: float = 5.0):
    devices = await BleakScanner.discover(timeout=timeout)
    return devices

device_searchterm = "Kantuta"


async def main():
    devices = await get_devices(timeout=5.0)

    correct_device = [d for d in devices if d.name and device_searchterm in d.name]

    if correct_device:
        correct_device = correct_device[0]
        print(f"Found: {correct_device.name} - {correct_device.address}")
    else:
        print("None found")

    results = await BleakScanner.discover(timeout=10.0, return_adv=True)
    for device, adv in results.values():
        if device.name and device_searchterm in device.name:
            print(f"{device.name}: {adv.rssi} dBm")

if __name__ == "__main__":
    asyncio.run(main())