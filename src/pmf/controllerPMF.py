import asyncio
from bleak import BleakScanner


async def get_devices(timeout: float = 5.0):
    devices = await BleakScanner.discover(timeout=timeout)
    return devices


async def main():
    devices = await get_devices(timeout=5.0)
    for device in devices:
        print(f"{device.name or 'Unknown'} - {device.address}")


if __name__ == "__main__":
    asyncio.run(main())
